# LumaFilm Community

**简体中文** · [English](README.en.md) · [在线图文指南](https://sunvictor23.github.io/LumaFilm-Guide/?lang=zh)

一款在本机完成照片调色的免费摄影软件，适用于 Apple 芯片 Mac 和 Android 手机。可以从原图开始调色，也可以导入自己的滤镜，为整组照片统一风格。无需注册 LumaFilm 账号，无广告、无订阅、无付费功能。

**[下载 Mac 版 · 1.7.1](https://github.com/SunVictor23/LumaFilm/releases/download/community-1.7.1-1.0.4/LumaFilm-Community-macOS-1.7.1.dmg) · [下载 Android 版 · 1.0.4](https://github.com/SunVictor23/LumaFilm/releases/download/community-1.7.1-1.0.4/LumaFilm-Community-Android-1.0.4.apk) · [全部版本](https://github.com/SunVictor23/LumaFilm/releases) · [校验值](SHA256SUMS)**

**第一次打开看到原图和空滤镜库是正常的。** 发行版附带 6 张示例照片，不附带第三方滤镜。无需下载预设就能调整照片、保存个人滤镜和导出成片。

[安装](#安装) · [快速上手](#快速上手) · [功能对照](#功能对照) · [滤镜资源](#滤镜资源) · [批量获取](#用脚本批量获取滤镜) · [导入步骤](#把下载结果导入-lumafilm) · [批量处理](#批量处理) · [使用许可](#使用许可)

[![Mac 专业模式，左侧是照片清单，底部是预设预览，右侧是直方图和调色参数](docs/zh/mac-editor.jpg)](docs/zh/mac-editor.jpg)

在左侧选照片，在底部试滤镜，再到右侧微调。上图用的是手动导入的 **IC Honey Tale**，强度设为 **78%**。

> 点图可查看大图。Mac 图来自实际应用窗口，手机图来自离线触控预览。图中出现的第三方预设均为演示时自行导入。

## 安装

请从下表下载对应的安装包。GitHub 自动生成的 Source code 压缩包只含本仓库的说明、配图和辅助脚本。

| 平台 | 安装文件 | 运行条件 |
| --- | --- | --- |
| Mac 1.7.1 | [LumaFilm-Community-macOS-1.7.1.dmg](https://github.com/SunVictor23/LumaFilm/releases/download/community-1.7.1-1.0.4/LumaFilm-Community-macOS-1.7.1.dmg) | Apple 芯片，macOS 15 或更新版本 |
| Android 1.0.4 | [LumaFilm-Community-Android-1.0.4.apk](https://github.com/SunVictor23/LumaFilm/releases/download/community-1.7.1-1.0.4/LumaFilm-Community-Android-1.0.4.apk) | [Android 7.0（API 24）](https://developer.android.com/tools/releases/platforms#7.0) 或更新版本，需兼容 OpenGL ES |

**Mac**　打开 DMG，将 **LumaFilm Community** 拖到 **Applications（应用程序）**，再从应用程序目录启动。本安装包采用本地签名，未经 Apple 公证。若系统拦截，请先核实文件来源，并按 macOS 的安全提示处理。

**Android**　将 APK 保存到手机，在文件管理器中打开并按系统提示安装。仅在信任来源时允许该来源安装应用。首次拍照、选择文件或保存至相册时，根据需要授予权限。安装后可独立使用，无需电脑或 Expo Go。

更新时请直接覆盖安装，无需先卸载。卸载前请先导出重要照片和个人预设。

<details>
<summary>查看 Mac 首次打开的界面和语言设置</summary>

底栏显示「导入滤镜」和「滤镜资源」时，可以直接选择「专业模式」开始调色。

[![Mac 首次启动，预设数量为零，底部提供导入入口](docs/zh/mac-first.jpg)](docs/zh/mac-first.jpg)

按 `⌘,` 打开设置。顶部切换语言，中间选主题，底部可更换程序坞图标。

[![语言、界面配色、程序坞图标与使用许可](docs/zh/mac-settings.png)](docs/zh/mac-settings.png)

</details>

## 快速上手

1. **选一张照片。** Mac 可从访达拖入文件或文件夹，也可以按 `⌘O`。Android 点右上角的添加照片按钮，从相册多选、拍照或选择文件夹。
2. **从原图调色。** Mac 切换到「专业模式」，Android 点「调整」。试着将曝光设为 +0.3，稍微降低高光，再提高阴影。点参数数值可精确输入。
3. **对比效果。** Mac 按住空格，Android 在未放大时按住主图。也可开启分屏，拖动分隔线比较同一区域。
4. **保存两种风格。** 用「编辑快照」保存当前照片的版本。要把调色用于其他照片，请保存为个人滤镜，或复制、粘贴调色参数。
5. **导出成片。** Mac 按 `⌘S`，Android 点「导出」。选格式和尺寸，另存一份成片。预览时的放大和平移不会裁切导出的照片。

**手机练习 · 不下载滤镜也能调色**

| ① 选图后点「调整」 | ② 曝光调至 +0.3 | ③ 点曲线图标，添加两点 |
| :---: | :---: | :---: |
| [![空滤镜库，底部有调整按钮](docs/zh/phone-start.jpg)](docs/zh/phone-start.jpg) | [![曝光滑块和右侧精确数值 0.3](docs/zh/phone-adjust.jpg)](docs/zh/phone-adjust.jpg) | [![RGB 总曲线上的两个控制点](docs/zh/phone-curves.jpg)](docs/zh/phone-curves.jpg) |

试着把左下方的点稍微拉低，再把右上方的点稍微抬高。暗部变深，亮部变亮。点撤销即可比较这一步的影响。

## 功能对照

**大图该用哪一端？** 4096 像素是 Android 编辑副本的长边上限。Mac 默认预览通常限制在 2800 像素，按 `⌘1` 可加载原始像素，导出时选「原尺寸」即可保留原图尺寸。

| 功能 | Mac | Android |
| --- | --- | --- |
| 照片导入 | 文件、多选、访达拖放、递归导入子文件夹 | 相册、相机、文件夹，每次最多 30 张 |
| 图片格式 | JPEG、PNG、HEIC、TIFF 等系统支持的格式 | JPEG、PNG、WebP、HEIC 等，以设备解码能力为准 |
| RAW / NEF | 支持系统可解码的机型，提供 RAW 显影 | 不提供桌面版 RAW 显影，建议先在 Mac 显影 |
| 手动调色 | 曝光、对比度、高光、阴影、色温、色调、饱和度、自然饱和度 | 同左 |
| 质感与曲线 | 胶片颗粒、暗角、褪色，RGB 总曲线与分通道曲线 | 同左，可触控编辑曲线 |
| 图像检查 | 直方图、EXIF、100% 实际像素、缩放和平移 | 双击缩放、双指捏合、单指平移、全屏查看 |
| 管理与历史 | 照片和滤镜置顶、收藏、搜索、最近使用、撤销、重做、快照 | 同左，长按照片名称或滤镜可置顶 |
| 个人滤镜 | 保存、分组、重命名、删除、导入、导出 | 保存、导入、系统分享 |
| 批量处理 | 参数同步、批量撤销、目录、命名规则、尺寸、质量、输出方案 | 多选同步、批量保存至相册、尺寸及 JPEG 质量 |
| 成片导出 | JPEG、PNG、TIFF | JPEG、PNG、分享当前照片 |
| 界面 | 简体中文、English、主题配色、可调整左右栏和底栏、程序坞图标 | 简体中文、English、自定义强调色、可调整滤镜栏高度 |

### Mac 的 RAW 与精细调色

| ① 确认原图尺寸 | ② 看直方图，调整白平衡 | ③ 微调质感与曲线 |
| :---: | :---: | :---: |
| [![Z6 NEF 的实际尺寸为 6048 × 4024，附机身、镜头、快门和 ISO 信息](docs/zh/panel-info.png)](docs/zh/panel-info.png) | [![RGB 直方图和 RAW 显影，曝光 +0.3 EV，色温 5300 K](docs/zh/panel-raw.png)](docs/zh/panel-raw.png) | [![质感、RGB 曲线和保存个人滤镜入口](docs/zh/panel-curve.png)](docs/zh/panel-curve.png) |

示例中的 Z6 NEF 实测可以按 **6048 × 4024** 导出。Mac 处理时还会检查单边不超过 100,000 像素、总计不超过 1.6 亿像素。这是程序的保护阈值，实际可处理尺寸还取决于可用内存、解码器和输出格式。

- 兼容的 NEF 等 RAW 文件经系统解码后进入 32 位浮点处理流程，先处理曝光和白平衡，再调色、应用滤镜。部分机型支持高光恢复。具体支持取决于 macOS、相机型号及 RAW 压缩格式。
- RAW 可导出 16 位 PNG 或 TIFF，JPEG 为 8 位。普通照片走 8 位流程。导出采用 sRGB，不复制原片 EXIF。建议保留原始文件。
- 双击滑块恢复默认值，按住 `Option` 拖动进行精调。各参数组可独立开关，便于比较。重置专业参数会保留已选滤镜和强度。
- 双击主图在适应窗口与 100% 之间切换，放大后拖动查看细节。拖动左右分隔条调整面板宽度，双击收起。底部滤镜栏拉高后会自动分成多行，双击分隔条恢复默认高度。

<details>
<summary>查看 Mac 分屏对比示例</summary>

[![分隔线左侧是彩色原图，右侧是黑白滤镜效果](docs/zh/mac-compare.jpg)](docs/zh/mac-compare.jpg)

按 `C` 打开对比，向左右拖动白色分隔线。可用山脊和水面反光来观察明暗层次。

</details>

### 安卓图片处理与手势

| 拖动分隔线 | 放大后单指平移 | 保存和恢复快照 |
| :---: | :---: | :---: |
| [![手机分屏，左边为原图，右边为黑白效果](docs/zh/phone-compare.jpg)](docs/zh/phone-compare.jpg) | [![画面左上角显示 2.0 倍放大](docs/zh/phone-zoom.jpg)](docs/zh/phone-zoom.jpg) | [![同一张照片的暖色暮光和银色湖面两个版本](docs/zh/phone-versions.jpg)](docs/zh/phone-versions.jpg) |

- 导入时生成本地 JPEG 编辑副本，长边上限为 4096 像素，不保留透明通道。导出 PNG 也无法恢复已丢失的细节、透明通道或 RAW 数据。
- 双击放大或还原，双指捏合可在 1–6 倍间缩放。松开任意一根手指后，可以用另一根继续拖动。分屏放大后，拖分隔线调整对比位置，在其他区域拖动可平移。
- 上下拖动滤镜栏顶端的短条，松手后自动重排行数。左右滑动切换预览页。点「调整」中的数值可精确输入，长按参数图标可复位该项。
- 另存为 8 位 JPEG 或 PNG，长边可选 1280、2048、3072 或 4096 像素，不放大小图。导出不会附带原照片的定位信息。

## 滤镜资源

可手动访问下面两个网站，也可使用下方的独立脚本。应用本身不会自动下载滤镜或代你登录。

| 网站 | 可以做什么 |
| --- | --- |
| [NikonPC](https://nikonpc.com/) | 在线浏览、编辑优化校准，使用网站的 **Download** 功能保存可用文件，然后在 LumaFilm 中导入。 |
| [尼康云创 · 创意色彩灵感库](https://imagingcloud.nikon.com.cn/recipe/release/?bookId=01HXDNNTHY1AZ6RVMMXSXY3BTK) | 查看创作者的示例和色彩方案。部分方案需要尼康账号及兼容相机，只支持相机同步。网页链接或样片不能当作 NP3 文件导入。 |

请先确认文件来源和授权范围，尤其是在收费项目中使用或向他人分享预设时。两个网站独立运营，LumaFilm 与其没有官方合作关系。

### 用脚本批量获取滤镜

[下载单文件脚本 sync_presets.py](scripts/sync_presets.py) · 支持 macOS、Windows 和 Linux，需要 Python 3.9 或更高版本。只用 Python 标准库，无需安装其他依赖。脚本在电脑上运行，不需要手机装 Python，也不会自动修改你的 LumaFilm 图库。

**如果你希望同时获得 NikonPC 和可导入的 IC 文件**，请使用下面的命令。把脚本保存到电脑的「下载」文件夹，在终端中运行。若从 GitHub 打开脚本，请用 **Download raw file** 保存原文件。若从 Mac 磁盘映像获取，请先将 `scripts/sync_presets.py` 拷贝到「下载」文件夹。

**Mac / Linux**

```bash
cd ~/Downloads
python3 sync_presets.py --with-community
```

**Windows PowerShell**

```powershell
Set-Location "$HOME\Downloads"
py -3 sync_presets.py --with-community
```

如果下载了整个项目，请在项目根目录运行 `python3 scripts/sync_presets.py --with-community`。Windows 中将 `python3` 换成 `py -3`。目录名称含空格时请用引号包住路径。

**为什么需要 `--with-community`？** 默认模式只访问 NikonPC（含新版目录）和尼康云创的公开数据。NikonPC 提供可导入文件，云创详情页通常只提供部分参数。加上此选项才会额外访问 [Nikon-Recipes 社区文件库](https://github.com/shouryan01/Nikon-Recipes)，按优化校准名称、基础模式和可见参数核对 NP3，并在本机生成带 `IC ` 名称前缀的 `.lumafilm` 适配文件。未公开的自定义曲线点及分区调色不能独立核实，适配结果可能与相机直出不同。

| 需求 | 命令（在脚本所在目录运行） |
| --- | --- |
| 只查看目录，不下载单个滤镜 | `python3 sync_presets.py --list-only` |
| 仅访问两站，获取 NikonPC 文件和云创公开参数 | `python3 sync_presets.py` |
| 只下载 NikonPC | `python3 sync_presets.py --source nikonpc` |
| 只获取 IC 并匹配社区 NP3 | `python3 sync_presets.py --source ic --with-community` |
| 使用已下载的 Nikon-Recipes ZIP，仍需联网读取云创详情 | `python3 sync_presets.py --source ic --ic-zip "Nikon-Recipes-main.zip"` |
| 每个目录只试前 3 项，指定输出目录 | `python3 sync_presets.py --limit 3 --output "./LumaFilm-Presets"` |

默认输出位于用户主目录下的 `Downloads/LumaFilm-Presets`。每次生成独立的时间戳文件夹，终端最后会显示完整路径。首次下载需要几分钟。中断后以相同输出目录重跑，可复用已验证的缓存。若网站更新后仍读到旧数据，加 `--refresh`。遇到拒绝访问或限流时，脚本会暂停向该域名发送请求，请稍后再试。

| 输出位置 | 用法 |
| --- | --- |
| `Import/NikonPC/` | 导入这里的 `.NCP`、`.NP2` 等预设文件。 |
| `Import/IC/` | 优先导入这里的 `.lumafilm`。在应用中搜索 `IC ` 即可识别。 |
| `Originals/IC/` | 社区 NP3 的原始字节备份。其内部名称可能没有 IC 前缀，不必与适配版重复导入。 |
| `Parameters/` | 网站公开的 JSON 参数，仅供查看，不能直接导入。 |
| `index.csv`、`unavailable.csv` | 全部条目和未生成文件的原因。查看 `source_url`、`community_url`、`status` 和 `notes` 列。 |

目录只在有对应文件时出现。本次完整测试得到 **180 个 NikonPC 文件和 136 个 IC 适配文件**。其中 18 个 IC 文件的快速锐化总项未设置，官网为 0，锐化分项及其他可核对参数一致，清单中标为 `matched-components`。另外 1 个 NikonPC 条目缺少基础模式，9 个 IC 方案没有匹配文件，6 个 IC 方案参数冲突，均未放入导入目录。网站更新后数量可能变化。

### 把下载结果导入 LumaFilm

**Mac**

1. 打开 LumaFilm Community，按 `⇧⌘O`，或在左侧「滤镜」清单中点「导入滤镜」。
2. 打开刚生成的时间戳文件夹，进入 `Import/NikonPC`。选中所需文件，或按 `⌘A` 全选后打开。也可直接把多个预设文件拖到应用窗口。
3. 进入 `Import/IC`，重复上述操作。请选里面的文件，避免把整个目录、CSV 或 JSON 当作滤镜导入。
4. 在「导入」中查找 Nikon 预设，在「个人」中查找 IC 适配版。选择照片，点击缩略图应用，按住空格对比原图。

[![导入后的 Mac 滤镜清单，左侧搜索 IC，底部个人分类展示多行缩略图](docs/zh/mac-import.jpg)](docs/zh/mac-import.jpg)

示例只导入了部分文件。左侧搜索 `IC` 可以缩小清单范围，底栏选择「个人」可以逐张比较。拖高底栏能看到更多行。

**Android**

1. 将需要的文件传到手机的「下载」目录。Mac 可通过支持文件传输的工具、网盘或聊天工具以**文件**形式发送。若打包成 ZIP，请先在手机上解压。
2. 打开 LumaFilm Community。空库首页点「导入滤镜文件」，或打开右上角设置，点「导入滤镜」。
3. 在系统文件选择器中打开「下载」，从 `Import/NikonPC` 或 `Import/IC` 中选一个文件。当前安卓版本一次导入一个，建议先挑选常用滤镜。
4. 导入成功后会应用到当前照片。在底部「滤镜」中切换「导入」或「个人」查看。找不到时，请切回「全部」并清除搜索和收藏筛选。

脚本仅在你主动运行时联网，不读取相册、不需要提供账号或 Cookie。请遵守各来源的使用条款。下载到本机不等于获准公开再分发或用于商业项目。请勿将下载结果、缓存或个人预设提交到公开仓库。

| 在滤镜库中导入或搜索 | 在「个人」中点按应用 | 到「照片」勾选多张 |
| :---: | :---: | :---: |
| [![搜索栏、导入按钮、保存预设和两个资源入口](docs/zh/phone-library.jpg)](docs/zh/phone-library.jpg) | [![手动导入后，手机底栏显示原图与五个 IC 预览](docs/zh/phone-looks.jpg)](docs/zh/phone-looks.jpg) | [![照片清单勾选了三张，显示同步调色和批量导出按钮](docs/zh/phone-select.jpg)](docs/zh/phone-select.jpg) |

### 兼容格式与分享

- **兼容格式**　两端支持 Nikon NCP、NP2、NP3、Cube LUT（`.cube`）和 LumaFilm 个人预设（`.lumafilm`）。复杂分区调色、机内专属效果和 RAW 参数不一定能完整还原。效果可能与相机直出或 NX Studio 有差异。
- **跨端交换**　优先使用 `.lumafilm`。该文件包含基础滤镜、强度和调色设置，不含照片。若用到 LUT，建议采用标准 0–1 输入范围、边长 2–64 的三维 LUT。安卓单个预设文件上限为 16 MB。Mac 还支持一维与更大的三维 LUT。
- **导出 Cube**　Mac 可将颜色变换导出为 33 阶三维 LUT，供其他调色软件使用。RAW 显影、锐化、颗粒和暗角等操作无法完整写入颜色查找表。应用本身不提供相机原始预设下载或回写。
- **缩略图**　「实际效果」带入当前调色，适合比较同一张照片套用不同滤镜后的结果。「纯滤镜效果」便于查看预设本身。保存过完整调色参数的个人滤镜使用自身配方。

**该保存快照还是导出预设？** 快照用来在同一张照片上切换版本。想把颜色带到另一张照片或另一台设备，请导出预设。

| 同一张照片 · 编辑快照 | 跨照片或设备 · 导出预设 |
| :---: | :---: |
| [![Mac 快照窗口中的两个版本及各自的恢复按钮](docs/zh/mac-snapshots.png)](docs/zh/mac-snapshots.png) | [![Mac 导出预设对话框，可选择 LumaFilm 或 Cube LUT](docs/zh/mac-preset.png)](docs/zh/mac-preset.png) |

## 批量处理

先调好一张参考照片，再选择其他照片。**同步调色会改动所选照片的编辑参数，批量导出可以直接使用每张照片各自的设置。** 建议在同步前给重要版本保存快照。

**Mac**　按住 `⌘` 点选不连续的照片，按住 `⇧` 连选，`⌘A` 全选当前清单。点「同步调色」后可从「照片」菜单撤销上次批量调整。已经单独继续编辑的照片会保留后续修改。批量导出时可指定目录、起始序号和命名模板，例如 `{index}_{name}_{filter}`。重名时自动追加序号。常用输出设置可以另存为方案。

**Android**　在「照片」中用圆圈勾选，或点「全选」。开启「只看收藏」时仅全选可见收藏照片。点「同步调色」复制当前照片的设置，点「批量导出」逐张保存。可中途停止，已经保存的照片会保留。单张导出失败后会继续处理其余照片并汇总结果。

[![Mac 已选三张，左下方是同步调色及批量导出，右上方显示导出数量](docs/zh/mac-selection.jpg)](docs/zh/mac-selection.jpg)

图中以「海岸晨光」为参考，已选 3 张。想保留每张照片自己的风格时，直接点「批量导出」，跳过「同步调色」。

| 单张导出 · 原尺寸 | 批量导出 · 先选目录 |
| :---: | :---: |
| [![单张照片导出的尺寸、格式和质量设置](docs/zh/mac-save.png)](docs/zh/mac-save.png) | [![批量导出三张照片的目录、命名规则和输出尺寸](docs/zh/mac-batch.png)](docs/zh/mac-batch.png) |

## Mac 常用快捷键

| 操作 | 快捷键 |
| --- | --- |
| 导入照片 / 文件夹 / 预设 | `⌘O` / `⌥⌘O` / `⇧⌘O` |
| 切换滤镜模式和专业模式 | `⌘E` |
| 上一张或下一张照片 / 上一个或下一个滤镜 | `↑ ↓` / `← →` |
| 查看原图 / 分屏对比 / 专注模式 | 按住空格 / `C` / 回车 |
| 100% 实际像素 / 适应窗口 | `⌘1` / `⌘0` |
| 撤销 / 重做 | `⌘Z` / `⇧⌘Z` |
| 复制 / 粘贴调色参数（专业模式） | `⌘C` / `⌘V` |
| 保存个人滤镜（专业模式） / 导出预设 | `⇧⌘S` / `⇧⌘E` |
| 导出照片 | `⌘S` |
| 查看快捷键 | `⇧⌘/` |

## 本地数据与常见问题

**照片保存在哪里？** Mac 记录原文件路径和调色，移除清单项目不会删除原片。外接盘暂时离线时，可在重新连接后从原路径再次导入。Android 在应用私有目录保存编辑副本。清除数据、卸载或更换设备前请导出成片和个人滤镜。两端不提供云备份。

**为什么导入后没有看到预期的样子？** 先取消「只看收藏」和搜索条件，切换到「全部」，检查强度及手动参数。只有样片或网页链接时，需要另行取得有权使用的预设文件。不同相机基础颜色、白平衡及屏幕也会影响观感。

**为什么手机不能导出原始分辨率的 NEF？** Android 编辑的是图片副本。需要 RAW 白平衡、原始分辨率或 16 位输出时，请在 Mac 上处理原片。

**遇到问题如何反馈？** 请提供软件版本、系统版本、设备型号、文件格式和复现步骤。可附脱敏截图，请勿公开含定位信息、私人照片或账号信息的完整日志。

## 使用许可

本软件由 [SunVictor23](https://github.com/SunVictor23) 独立维护。

**允许商业摄影与收费修图。** 个人、摄影师、工作室和企业可以用 LumaFilm 编辑有权使用的照片，为客户交付作品、销售成片、制作广告与电商图片。开发者不因你使用本软件而要求成片署名或收入分成。

**未经权利人事先书面许可，禁止将软件或其代码本身商业化。** 禁止换标转售、收费分发、付费捆绑、植入广告、集成到商业产品，或向他人有偿提供软件访问权、在线编辑平台及 API。可以保留全部声明，按非商业目的免费分享未修改的完整安装包。

应用本体仅提供安装包，不公开应用源代码。独立的预设获取脚本可查看、修改并在保留声明的前提下免费用于非商业分享，具体范围见脚本开头。第三方组件、照片及外部滤镜适用各自许可。详见应用设置中的使用许可与第三方声明。

## 支持 LumaFilm

LumaFilm 是一款由个人独立开发和维护的免费摄影软件。所有功能均可免费使用，无广告、无订阅、无付费功能。

如果你喜欢这个项目，欢迎通过 [Star](https://github.com/SunVictor23/LumaFilm)、[提交 Issue](https://github.com/SunVictor23/LumaFilm/issues)、反馈问题或分享使用经验支持它。你也可以自愿请开发者喝一杯咖啡 ☕

打赏完全自愿，不构成购买软件或服务，不提供任何额外功能、滤镜、优先支持或其他专属权益。无论是否打赏，所有用户均享有相同的软件功能和更新。
