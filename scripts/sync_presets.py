#!/usr/bin/env python3
"""Download public NikonPC profiles and Nikon Imaging Cloud (China) recipe settings.

Python 3.9+ standard library only. Does not use accounts, cookies or local photos.
Run with --help. Downloaded content is not part of the LumaFilm distribution.

Copyright (c) 2026 SunVictor23. This standalone script may be inspected,
modified and shared free of charge for noncommercial purposes with this notice.
Commercialization of the script requires written permission. No rights in
third-party presets or the LumaFilm app source code are granted by this notice.
"""
import argparse
import ast
import bisect
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import datetime
import hashlib
from html.parser import HTMLParser
import io
import json
import math
from pathlib import Path
import plistlib
import re
import struct
import sys
import tempfile
import threading
import time
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit, quote
from urllib.request import Request, build_opener, HTTPRedirectHandler
import zipfile

PC = 'https://nikonpc.com/'
BETA = 'https://beta.nikonpc.com/'
IC = 'https://imagingcloud.nikon.com.cn'
BOOK = '01HXDNNTHY1AZ6RVMMXSXY3BTK'
GALLERY = IC + '/recipe/release/?bookId=' + BOOK
API = 'https://api.user.cwp.imagingcloud.nikon.com.cn/bff/recipe/release'
REPO = 'shouryan01/Nikon-Recipes'
ARCHIVE = 'https://codeload.github.com/' + REPO + '/zip/refs/heads/main'
MAX_ZIP = 24 * 1024 * 1024
MAX_PROFILE = 1024 * 1024
HOSTS = {urlsplit(u).hostname for u in (PC, BETA, API, ARCHIVE)}
BASES = {1:'Standard', 962:'Neutral', 195:'Vivid', 1613:'Monochrome',
         1158:'Portrait', 1223:'Landscape', 20:'D2X', 981:'D2X', 214:'D2X',
         654:'Flat', 32:'Flexible', 2050:'Morning'}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False).encode('utf-8')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        temp = Path(out.name)
        try:
            out.write(data)
            out.close()
            temp.replace(path)
        finally:
            if temp.exists():
                temp.unlink()


def safe_name(name, key):
    name = unicodedata.normalize('NFC', ' '.join(name.split()))
    name = re.sub(r'[\\/:*?"<>|\x00-\x1f\x7f]', '_', name).strip('. ')
    name = name.encode()[:140].decode('utf8', 'ignore').rstrip('. ') or 'Untitled'
    return name + ' [' + key + ']'


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class Client:
    """Space requests per origin. Cache only validated, public payloads."""
    def __init__(self, out, refresh):
        self.cache = out / '.cache-v1'
        self.refresh = refresh
        self.lock = threading.Lock()
        self.next_at = defaultdict(float)
        self.stopped = set()
        self.calls = 0
        self.hits = 0

    def fetch(self, url, body=None, cap=4*1024*1024):
        host = urlsplit(url).hostname
        require(host in HOSTS and url.startswith('https://'), 'unexpected host')
        headers = {'User-Agent': 'LumaFilm-PresetSync/1.0'}
        data = None
        if body is not None:
            if url.startswith(API):
                data = json.dumps(body, separators=(',', ':')).encode()
                headers.update({'Origin': IC, 'Content-Type': 'application/json'})
            else:
                data = urlencode(body).encode()
        req = Request(url, data, headers)
        for attempt in range(3):
            while True:
                with self.lock:
                    if host in self.stopped:
                        raise RuntimeError('requests paused for ' + host)
                    now = time.monotonic()
                    delay = self.next_at[host] - now
                    if delay <= 0:
                        self.next_at[host] = now + 0.65
                        self.calls += 1
                        break
                time.sleep(delay)
            try:
                with build_opener(NoRedirect).open(req, timeout=25) as response:
                    buf = response.read(cap + 1)
                    require(0 < len(buf) <= cap, 'empty or oversized response')
                    return buf
            except HTTPError as e:
                if e.code in (401, 403, 429):
                    with self.lock:
                        self.stopped.add(host)
                if e.code not in (500, 502, 503, 504) or attempt == 2:
                    raise RuntimeError(f'{host}: HTTP {e.code}') from None
            except (URLError, TimeoutError, ConnectionError):
                if attempt == 2:
                    raise
            time.sleep(2 ** (attempt+1))

    def cached(self, key, request, validate):
        require(re.fullmatch(r'[\w.-]+', key), 'bad cache key')
        path = self.cache / key
        if not self.refresh and path.is_file():
            try:
                data = path.read_bytes()
                validate(data)
                with self.lock:
                    self.hits += 1
                return data
            except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError, struct.error, zipfile.BadZipFile):
                pass
        data = request()
        validate(data)
        write(path, data)
        return data


class Options(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = {}

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        path = fields.get('value') or ''
        if tag == 'option' and path.lower().endswith('.ncp'):
            require(not path.startswith(('/', '\\')) and '..' not in path and ':' not in path, 'invalid profile path')
            title = (fields.get('title') or path).split(';')[0].strip()
            self.items[path] = (digest(path.encode())[:16], title, path)


def main_catalog(client):
    parser = Options()
    parser.feed(client.fetch(PC).decode('utf-8'))
    require(parser.items, 'NikonPC catalog not recognized')
    return list(parser.items.values())


def beta_catalog(client):
    def walk(node, prefix=''):
        for item in node['files']:
            key = item['id']
            ext = Path(item['name']).suffix.upper()
            require(re.fullmatch('[a-f0-9]{16}', key), 'invalid NikonPC ID')
            if ext in ('.NCP', '.NP2', '.NP3'):
                yield key, ext, prefix + item['name']
        for folder in node['folders']:
            yield from walk(folder, prefix + folder['label'] + '/')
    items = list(walk(json.loads(client.fetch(BETA + 'api/presets'))))
    require(items, 'NikonPC beta catalog not recognized')
    return items


def ic_catalog(client):
    raw = json.loads(client.fetch(API, {'ownerUserId':'nikon', 'bookId':BOOK,
                                        'sortType':0, 'lang_code':'zh-cn', 'country':None}))
    require(not raw.get('error_code') and any(b['id'] == BOOK for b in raw['recipe_book']), 'IC book unavailable')
    items = {}
    for item in raw['recipe']:
        key = item['id']
        require(re.fullmatch('[0-9A-Z]{26}', key), 'invalid IC ID')
        items[key] = (key, item['name'], item['picture_controll_name'], item['public_date'])
    require(items, 'IC catalog empty')
    return list(items.values())


def ic_detail(client, item):
    key, name, ctrl, date = item
    def request():
        raw = client.fetch(API + '/detail', {'country':None, 'language':'zh-cn', 'recipeId':key,
                           'sortType':'0', 'isPagination':'false', 'isQueryLang':'true'})
        r = json.loads(raw)['recipe']
        # No signed thumbnail URLs, creator biographies, or session information.
        return dump({k:r[k] for k in ('id','name','public_date','image_composition_settings')})

    def validate(data):
        row = json.loads(data)
        info = row['image_composition_settings']['picture_controll_information']
        require(row['id'] == key and row['name'] == name and row['public_date'] == date
                and info['pictureControlName'].casefold() == ctrl.casefold(), 'IC list/detail mismatch')
    return client.cached('ic-' + key + '-' + digest(date.encode())[:10] + '.json', request, validate)


def pc_params(client, item):
    key, _, path = item
    def request():
        raw = client.fetch(PC + '?cmd=loadNpc', {'name':path, '_http[type]':'iframe', '_http[id]':1}, 256*1024)
        text = raw.decode('utf8')
        # Parse only a data literal. Never execute JavaScript downloaded from a site.
        obj = text[text.index('{'):text.rindex('}')+1]
        obj = re.sub(r'(:\s*)(null|false|true)(?=\s*[,}])',
                     lambda m: m[1]+{'null':'None','false':'False','true':'True'}[m[2]], obj)
        return dump(ast.literal_eval(obj))

    def validate(data):
        p = json.loads(data)
        require(p['filename'].lower() == path.split('/')[-1].lower(), 'NikonPC filename mismatch')
        pc_signature(p)
    return client.cached('pc-' + key + '.json', request, validate)


def pc_signature(p):
    lut = tuple(map(int, p['lutSource'].split()))
    require(len(lut) == 257 and min(lut) >= 0 and max(lut) <= 32767, 'bad NikonPC curve')
    return (p['picCtrl'] or 'D2X', int(p['sharpening']), int(p.get('saturation',0)),
            int(p.get('hue',0)), int(p.get('filterEffect',80))-80, int(p.get('toningType',80))-80,
            int(p['toning']) if p.get('toningType','80') != '80' else 0, 0, 0, lut)


def profile(data, ext):
    require(48 <= len(data) <= MAX_PROFILE and data.startswith(b'NCP\0') and data[-4:] == bytes(4),
            'incomplete Nikon file')
    tags = {}
    if ext == '.NCP':
        require(len(data) in (52,638) and struct.unpack_from('>II', data, 4) == (1,36), 'bad NCP size')
        name = data[16:36]
        base = int.from_bytes(data[36:38], 'big')
        a = [x - 128 if x not in (0,1,255) else 0 for x in data[40:48]]
        if len(data) == 638:
            require(struct.unpack_from('>II',data,48)==(2,578), 'invalid NCP curve')
            tags[2] = data[56:-4]
        else:
            require(data[41] != 1, 'missing NCP curve')
    else:
        require(ext in ('.NP2','.NP3') and data[12:14] == (b'02' if ext=='.NP2' else b'03'), 'unsupported Nikon format')
        i = 4
        while i+8 <= len(data)-4:
            key, n = struct.unpack_from('>II', data, i)
            i += 8
            require(key and key not in tags and i+n <= len(data)-4, 'bad Nikon field')
            tags[key] = data[i:i+n]
            i += n
        require(i == len(data)-4 and len(tags[256]) == 4 and len(tags[768])==2 and tags[1536], 'missing Nikon field')
        name = tags[512]
        base = int.from_bytes(tags[768], 'big')
        a = [value(tags, n) for n in (6,8,9,10,11,12,13,14)]
    title = name.split(b'\0')[0].decode('utf-8').strip()
    require(title, 'missing profile name')
    curve = tags.get(2)
    require(curve is None or len(curve)==578, 'bad curve size')
    lut = struct.unpack_from('>257H', curve, 64) if curve else ()
    require(not lut or max(lut)<=32767, 'invalid curve range')
    if lut:
        a[1] = a[2] = 0
    return title, (BASES.get(base, str(base)), a[0], *a[3:], a[1], a[2], lut), tags


def value(tags, number):
    raw = tags.get(number*256) or b'\x80'
    return scalar(raw[0]) / (4 if raw[1:2] == b'\x04' else 1)


def scalar(x):
    return 0 if x in (0,1,255) else x-128


def beta_file(client, item):
    key, ext, _ = item
    return client.cached('beta-' + key + ext, lambda:client.fetch(BETA+'preset/'+key, cap=MAX_PROFILE),
                         lambda data:profile(data,ext))


def pc_export(client, p):
    # Use the same form as the public editor. The spelling of the command is intentional.
    curve = p['splain']
    fields = {'RegistrationName':p['name'], 'PicCtrlItem':p['picCtrl'], 'reserved02':p['reserved02'],
              'customCurveFlag':'1', 'sharpening':p['sharpening'],
              'fileName':re.sub(r'\D','',p['filename'])[-2:] or '01', '_http[id]':1,
              'points':','.join(str(v) for pair in curve['points'] for v in pair)}
    for k in ['minInput','minOutput','maxInput','maxOutput','gamma']:
        fields[k] = curve[k]
    if p['picCtrl']=='Monochrome':
        fields.update(selFilterEffects=p['filterEffect'], selToningType=p['toningType'], toning=p['toning'])
    else:
        fields.update(saturation=p['saturation'], hue=p['hue'])
    def validate(data):
        require(len(data)==638, 'missing custom curve in export')
        profile(data,'.NCP')
    return client.cached('export-'+digest(dump(fields))+'.NCP',
                         lambda:client.fetch(PC+'?cmd=dowloadModefiedNpc',fields,MAX_PROFILE), validate)


def read_archive(data):
    # Read selected small files in memory. Never extract archive paths or execute code.
    require(len(data) <= MAX_ZIP, 'archive too large')
    candidates = defaultdict(list)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        require(len(z.infolist()) <= 12000, 'too many archive entries')
        for entry in z.infolist():
            path = entry.filename.split('/')
            if (len(path) < 2 or path[-2] not in ('Nikon Creators','Color Grading')
                    or not path[-1].lower().endswith('.np3') or '..' in path
                    or entry.file_size not in (392,978) or entry.flag_bits & 1):
                continue
            try:
                raw = z.read(entry)
                name, _, tags = profile(raw,'.NP3')
                require(tags[256] == b'0310', 'unsupported picture control')
                require(name.casefold() == path[-1][:-4].casefold(), 'internal name mismatch')
            except (KeyError, ValueError, IndexError, struct.error, zipfile.BadZipFile, NotImplementedError):
                continue
            candidates[name.casefold()].append((raw, '/'.join(path[-2:])))
        revision = z.comment.decode('ascii','ignore')
    require(candidates, 'no supported NP3 files in Nikon Creators or Color Grading')
    return candidates, revision if re.fullmatch('[0-9a-f]{40}', revision) else 'main'


def compare_ic(tags, info):
    """Check the public fields only. Nikon does not publish custom curve points."""
    fields = {'quickSharp':20, 'sharpening':6, 'middleRangeSharp':22, 'clarity':7}
    flexible = info['baseName']=='FLEXIBLE COLOR'
    if flexible:
        rows = info['fc_picture_controll_settings']
        fields.update(contrast=25, highlight=26, shadow=27, whiteLevel=28, blackLevel=29, saturation=30)
        require(tags[768] == b'\x00\x20', 'different base mode')
    else:
        require(info['baseName']=='MORNING' and tags[768]==b'\x08\x02', 'unsupported base mode')
        rows = info['picture_controll_settings']
        fields.update(effectLevel=21, contrast=8, brightness=9, saturation=10,
                      hue=11, filterEffect=12, toning=13)
    require(len(rows)==len(fields) and {r['phys'] for r in rows}==set(fields), 'incomplete IC fields')
    mismatch, note = [], ''
    for row in rows:
        k = row['phys']
        v = row['param'] or row['value']
        raw = tags[fields[k]*256]
        require(len(raw)==2, 'bad field '+k)
        if v == 'gamma':
            ok = 2 in tags and raw[0] == 1
        elif v == '-':
            ok = raw[0] == 255
        elif k == 'quickSharp' and float(v)==0 and raw[0]==255:
            # The three detailed sharpening controls must still match independently.
            ok = True
            note = 'quickSharp unset vs 0; sharpening components match'
        else:
            actual = (raw[0]-128)*raw[1] if k=='effectLevel' else value(tags,fields[k])
            ok = raw[0] not in (1,255) and actual == float(v)
            if k == 'contrast' and 2 in tags:
                ok = False
        if not ok:
            mismatch.append(k)
    return mismatch, note


def clamp(x):
    return max(0.0,min(1.0,x))


def bake_cube(tags):
    """Approximate Nikon flexible color with LumaFilm's 17-point RGB table, red fastest."""
    contrast, hi, lo, white, black, sat = [value(tags,n)/100 for n in range(25,31)]
    blend = tags[31*256]
    zone = tags[32*256]
    require(len(blend)>=24 and len(zone)>=20, 'truncated color controls')
    mix = [tuple(scalar(c)/100 for c in blend[i:i+3]) for i in range(0,24,3)]
    angles = (0,30,60,120,180,240,275,315,360)
    grade = []
    for i in (0,4,8):
        a = math.radians(int.from_bytes(zone[i:i+2], 'big') & 4095)
        grade.append(tuple(math.cos(a+offset)*scalar(zone[i+2])/380 + scalar(zone[i+3])/280
                           for offset in (0,-2.094395,2.094395)))
    power = 2-clamp((zone[16]-128)/100)
    balance = (zone[18]-128)/100
    def tone(x):
        l, d = x*x, (1-x)**2
        x += (l*hi+d*lo)*0.32 + (white*l*l+black*d*d)*0.35
        return clamp((x-0.5)*(1+contrast*0.85)+0.5)

    ramp = [tone(i/16) for i in range(17)]
    out = bytearray()
    for b0 in ramp:
        for g0 in ramp:
            for r0 in ramp:
                grey = 0.2126*r0+0.7152*g0+0.0722*b0
                r,g,b = (clamp(grey+(v-grey)*(1+sat)) for v in (r0,g0,b0))
                peak = max(r,g,b)
                chroma = peak-min(r,g,b)
                if chroma > 0.001:
                    hue = ((g-b)/chroma if peak==r else
                           2+(b-r)/chroma if peak==g else 4+(r-g)/chroma)
                    hue = (hue%6)*60
                    k = min(7, bisect.bisect_right(angles,hue)-1)
                    t = (hue-angles[k])/(angles[k+1]-angles[k])
                    turn, gain, lift = (x+(y-x)*t for x,y in zip(mix[k],mix[(k+1)%8]))
                    mid = 0.213*r+0.715*g+0.072*b
                    cos = math.cos(turn*0.54)
                    sin = math.sin(turn*0.54)/math.sqrt(3)
                    r,g,b = (mid+((v-mid)*cos+cross*sin)*(1+gain)+lift*chroma*0.4
                             for v,cross in ((r,b-g),(g,r-b),(b,g-r)))
                level = clamp(0.213*r+0.715*g+0.072*b+balance*0.35)
                light, dark = level**power, (1-level)**power
                rgb = [clamp(v+grade[0][j]*light+grade[1][j]*(1-light-dark)+grade[2][j]*dark)
                       for j,v in enumerate((r,g,b))]
                out.extend(struct.pack('<3f4x',*rgb))
    return dict(one=0,side=17,low=[0.0]*3,high=[1.0]*3,values=bytes(out))


def portable_ic(raw, title, key):
    """Use a portable file to keep 'IC ' in the UI without altering the NP3."""
    _, sig, tags = profile(raw,'.NP3')
    base, sharp, sat, hue, filt, tint, tone, contrast, brightness, lut = sig
    params = dict.fromkeys(('exposure','contrast','highlights','shadows','warmth','tint',
                            'saturation','vibrance','grain','vignette','fade'),0.0)
    params['curves'] = [dict(points=[dict(x=0.0,y=0.0),dict(x=1.0,y=1.0)]) for _ in range(4)]
    # Swift's PropertyListDecoder rejects a Double that cannot be represented
    # exactly as Float. Round the derived coefficient to IEEE binary32 first.
    sharp = struct.unpack('<f', struct.pack('<f', sharp+0.35*value(tags,7)+0.4*value(tags,22)))[0]
    preset = dict(id='ic-'+key, name=title[:80], group='个人', path='个人滤镜', collection='IC · 尼康云创',
                  base='Nikon' if base=='Morning' else base, lut=list(lut), sat=sat, hue=hue,
                  sharp=sharp, contrast=contrast,
                  brightness=brightness, tone=tone, filter=int(filt), tint=int(tint),
                  saved=dict(strength=1.0,adjustments=params))
    if base=='Flexible':
        preset['cube'] = bake_cube(tags)
    return plistlib.dumps({'version':1,'preset':preset}, fmt=plistlib.FMT_BINARY, sort_keys=False)


def cell(value):
    text = ' '.join(str(value).split())
    return "'" + text if text.startswith(('=', '+', '-', '@')) else text


def csv_bytes(rows):
    out = io.StringIO(newline='')
    writer = csv.writer(out)
    writer.writerow(['source','id','name','status','import_file','np3_backup','settings_file',
                     'source_url','community_url','notes'])
    writer.writerows([cell(v) for v in row] for row in rows)
    return out.getvalue().encode('utf-8-sig')


def collect(client, items, func):
    def worker(item):
        try:
            return func(client, item), ''
        except Exception as exc:
            return None, str(exc)[:180] or type(exc).__name__
    pool = ThreadPoolExecutor(max_workers=3)
    try:
        for i, (item, result) in enumerate(zip(items, pool.map(worker, items)),1):
            if i % 25 == 0 or i == len(items):
                print(f'  {func.__name__}: {i}/{len(items)}', flush=True)
            yield item, *result
    finally:
        pool.shutdown(wait=True, cancel_futures=True)


class Sync:
    def __init__(self, args):
        self.args = args
        root = args.output.expanduser().resolve()
        root.mkdir(parents=True, exist_ok=True)
        self.client = Client(root,args.refresh)
        self.path = Path(tempfile.mkdtemp(prefix=datetime.now().strftime('%Y%m%d-%H%M%S-'), dir=root))
        self.rows = []

    def put(self, folder, name, data):
        path = self.path / folder / name
        require(not path.exists(), 'duplicate output filename')
        write(path,data)
        return path.relative_to(self.path).as_posix()

    def record(self, source, key, title, status, url, primary='', backup='', settings='', repo='', reason=''):
        row = (source,key,title,status,primary,backup,settings,url,repo,reason)
        self.rows.append(row)
        if status=='error':
            print(f'  ! {source} {key}: {reason}',file=sys.stderr,flush=True)

    def catalog(self, name, url, fn):
        try:
            return fn(self.client)[:self.args.limit]
        except Exception as e:
            self.record(name,'catalog',name,'error',url,reason=str(e)[:180])
            return []

    def pc(self):
        main = self.catalog('NikonPC',PC,main_catalog)
        beta = self.catalog('NikonPC-beta',BETA,beta_catalog)
        print(f'NikonPC: {len(main)} editor entries, {len(beta)} binary entries',flush=True)
        if self.args.list_only:
            for key,title,path in main:
                self.record('NikonPC',key,title,'listed',PC,reason=path)
            for key,_,path in beta:
                self.record('NikonPC-beta',key,path,'listed',BETA+'preset/'+key)
            return

        # Coalesce matching editor and binary records by their curve and settings.
        # Keep distinct labels and variants rather than deduplicating by filename.
        binaries = defaultdict(list)
        for (key,ext,path),data,err in collect(self.client,beta,beta_file):
            if err:
                self.record('NikonPC-beta',key,path,'error',BETA+'preset/'+key,reason=err)
                continue
            title,sig,_ = profile(data,ext)
            binaries[sig].append((title,key,ext,data))

        exports = []
        for item,raw,err in collect(self.client,main,pc_params):
            key,title,remote = item
            if err:
                self.record('NikonPC',key,title,'error',PC,reason=err)
                continue
            params = json.loads(raw)
            stem = safe_name(title,key)
            meta = self.put('Parameters/NikonPC',stem+'.json',raw)
            matches = binaries[pc_signature(params)]
            if matches:
                match = next((b for b in matches if b[0].casefold()==title.casefold()),matches[0])
                matches.remove(match)
                label,bid,ext,data = match
                filename = self.put('Import/NikonPC',stem+ext,data)
                self.record('NikonPC',key,title,'binary',BETA+'preset/'+bid,
                            primary=filename,settings=meta,reason=remote+' | '+label)
            elif not params.get('picCtrl'):
                self.record('NikonPC',key,title,'parameters-only',PC,settings=meta,reason='missing base mode')
            else:
                exports.append((key,title,params,stem,meta))

        def editor_export(client, item):
            return pc_export(client,item[2])
        for (key,title,_,stem,meta),data,err in collect(self.client,exports,editor_export):
            if err:
                self.record('NikonPC',key,title,'error',PC,settings=meta,reason=err)
                continue
            filename = self.put('Import/NikonPC',stem+'.NCP',data)
            self.record('NikonPC',key,title,'editor-export',PC,primary=filename,settings=meta)
        for group in binaries.values():
            for name,key,ext,data in group:
                filename = self.put('Import/NikonPC',safe_name(name,key)+ext,data)
                self.record('NikonPC-beta',key,name,'binary',BETA+'preset/'+key,primary=filename)

    def community(self):
        if self.args.ic_zip:
            path = self.args.ic_zip.expanduser()
            require(path.stat().st_size <= MAX_ZIP,'archive too large')
            entries,_ = read_archive(path.read_bytes())
            return entries,'local-zip'
        raw = self.client.fetch(ARCHIVE,cap=MAX_ZIP)
        entries,revision = read_archive(raw)
        return entries,'https://github.com/'+REPO+'/blob/'+revision+'/'

    def ic(self):
        items = self.catalog('IC',GALLERY,ic_catalog)
        print(f'Nikon Imaging Cloud: {len(items)} recipes',flush=True)
        use_zip = self.args.with_community or self.args.ic_zip
        candidates,origin = {},''
        if items and use_zip and not self.args.list_only:
            try:
                candidates, origin = self.community()
            except Exception as e:
                self.record('IC','community','NP3','error',GALLERY,reason=str(e)[:180])
        if self.args.list_only:
            for key,name,ctrl,_ in items:
                self.record('IC',key,'IC '+name,'listed',IC+'/recipe/release/detail/?id='+key,reason=ctrl)
            return
        for item,raw,err in collect(self.client,items,ic_detail):
            key,name,ctrl,_ = item
            title = 'IC '+' '.join(name.split())
            url = IC+'/recipe/release/detail/?id='+key+'&sortType=0&recipe_lang=zh-cn'
            if err:
                self.record('IC',key,title,'error',url,reason=err)
                continue
            stem = safe_name(title,key)
            info = json.loads(raw)['image_composition_settings']['picture_controll_information']
            meta = self.put('Parameters/IC',stem+'.json',raw)
            if not use_zip:
                self.record('IC',key,title,'parameters-only',url,settings=meta,reason='no public NP3 in official response')
                continue
            group = candidates.get(ctrl.casefold(),[])
            if len(group)!=1:
                self.record('IC',key,title,'ambiguous' if group else 'unmatched',url,settings=meta,reason=ctrl)
                continue
            data,member = group[0]
            src = origin + quote(member) if origin!='local-zip' else 'local-zip/'+member
            try:
                _,_,tags = profile(data,'.NP3')
                differences,note = compare_ic(tags,info)
                if differences:
                    self.record('IC',key,title,'conflict',url,settings=meta,repo=src,reason=', '.join(differences))
                    continue
                portable = portable_ic(data,title,key)
                require(plistlib.loads(portable)['preset']['name']==title[:80], 'bad portable file')
            except (ValueError, TypeError, KeyError, IndexError, struct.error) as e:
                self.record('IC',key,title,'unsupported',url,settings=meta,repo=src,reason=str(e))
                continue
            backup = self.put('Originals/IC',stem+'.NP3',data)
            primary = self.put('Import/IC',stem+'.lumafilm',portable)
            self.record('IC',key,title,'matched-components' if note else 'matched',url,
                        primary,backup,meta,src,note)

    def finish(self):
        write(self.path/'index.csv',csv_bytes(self.rows))
        missing = [r for r in self.rows if not r[4] and r[3]!='listed']
        write(self.path/'unavailable.csv',csv_bytes(missing))
        stats = Counter(r[3] for r in self.rows)
        totals = Counter('IC' if r[0]=='IC' else 'NikonPC' for r in self.rows if r[4])
        print('Output:',self.path)
        print('Import/NikonPC:',totals['NikonPC'],' Import/IC:',totals['IC'],
              ' Unavailable:',len(missing),' Cached:',self.client.hits)
        print('Status:',dict(stats))
        return 1 if stats['error'] else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', choices=('all','nikonpc','ic'), default='all')
    parser.add_argument('--output', type=Path, default=Path.home()/'Downloads'/'LumaFilm-Presets',
                        help='Root containing the private cache and timestamped runs')
    parser.add_argument('--list-only', action='store_true', help='Catalog only, no individual downloads')
    parser.add_argument('--limit',type=int,help='Maximum items per catalog (main, beta, IC)')
    parser.add_argument('--refresh',action='store_true',help='Ignore validated caches for this run')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--with-community',action='store_true',
                       help='Also check shouryan01/Nikon-Recipes on GitHub for matching IC NP3 files')
    group.add_argument('--ic-zip',type=Path,help='Match an existing Nikon-Recipes ZIP locally instead of contacting GitHub')
    args = parser.parse_args(argv)
    if args.limit is not None and args.limit<1:
        parser.error('--limit must be positive')
    if (args.with_community or args.ic_zip) and (args.source=='nikonpc' or args.list_only):
        parser.error('IC matching requires downloading IC details')
    # Keep a user's raw files and account-independent cache out of the project.
    run = Sync(args)
    try:
        if args.source!='ic':
            run.pc()
        if args.source!='nikonpc':
            run.ic()
    except KeyboardInterrupt:
        print('Interrupted. Rerun with the same output folder to reuse validated data.',file=sys.stderr)
        run.finish()
        return 130
    return run.finish()


if __name__=='__main__':
    sys.exit(main())
