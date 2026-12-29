# LumaFilm Community

[简体中文](README.md) · **English** · [Online visual guide](https://sunvictor23.github.io/LumaFilm-Guide/?lang=en)

LumaFilm is a free, local photo editor for Apple silicon Macs and Android phones. Start with an original photo or import a preset, then apply a consistent look to a whole shoot. You do not need a LumaFilm account. There are no ads, subscriptions, or paid features.

**[Download for Mac · 1.7.1](https://github.com/SunVictor23/LumaFilm/releases/download/community-1.7.1-1.0.4/LumaFilm-Community-macOS-1.7.1.dmg) · [Download for Android · 1.0.4](https://github.com/SunVictor23/LumaFilm/releases/download/community-1.7.1-1.0.4/LumaFilm-Community-Android-1.0.4.apk) · [All releases](https://github.com/SunVictor23/LumaFilm/releases) · [Checksums](SHA256SUMS)**

**An empty filter library on first launch is normal.** This edition comes with six sample photos and no third-party presets. You can edit, save your own looks, and export finished images without downloading anything.

[Installation](#installation) · [First edit](#first-edit) · [Feature comparison](#feature-comparison) · [Filter resources](#filter-resources) · [Download script](#download-presets-with-the-optional-script) · [Import steps](#import-the-downloaded-files-into-lumafilm) · [Batch editing](#batch-editing) · [Usage rights](#usage-rights)

[![Mac Pro mode with a photo library, filter previews, histogram and adjustment controls](docs/en/mac-editor.jpg)](docs/en/mac-editor.jpg)

Choose a photo on the left, preview looks along the bottom, then fine-tune on the right. This example uses a manually imported **IC Honey Tale** look at **78%** strength.

> Select an image for a larger view. Mac screenshots show the app running on macOS. Phone screens are from an offline touch preview. The third-party presets shown were imported for this walkthrough.

## Installation

Use the installer for your platform below. GitHub’s automatic source archives contain the repository documentation, screenshots, and utility script.

| Platform | Installer | Requirements |
| --- | --- | --- |
| Mac 1.7.1 | [LumaFilm-Community-macOS-1.7.1.dmg](https://github.com/SunVictor23/LumaFilm/releases/download/community-1.7.1-1.0.4/LumaFilm-Community-macOS-1.7.1.dmg) | Apple silicon and macOS 15 or later |
| Android 1.0.4 | [LumaFilm-Community-Android-1.0.4.apk](https://github.com/SunVictor23/LumaFilm/releases/download/community-1.7.1-1.0.4/LumaFilm-Community-Android-1.0.4.apk) | [Android 7.0 (API 24)](https://developer.android.com/tools/releases/platforms#7.0) or later with compatible OpenGL ES support |

**Mac** — Open the DMG, drag **LumaFilm Community** to **Applications**, then launch it from there. This build is signed locally and has not been notarized by Apple. If macOS blocks it, verify the source of the file before following the system security prompts.

**Android** — Save the APK to your phone and open it in your file manager. Allow installation from that source only if you trust it. Grant access to the camera, selected files, or photo library as needed. The installed app runs independently of a computer or Expo Go.

Install updates over the existing app. If you need to uninstall, export your important photos and presets first.

<details>
<summary>See the Mac welcome screen and language settings</summary>

When the filmstrip offers **Import Filters** and **Filter resources**, you can go straight to **Pro** to edit the original.

[![First launch on Mac with an empty filter library and import controls](docs/en/mac-first.jpg)](docs/en/mac-first.jpg)

Press `⌘,` to open Settings. Choose a language at the top, a theme in the middle, and a Dock icon at the bottom.

[![Language, appearance, Dock icon and terms in Mac Settings](docs/en/mac-settings.png)](docs/en/mac-settings.png)

</details>

## First edit

1. **Choose a photo.** On Mac, drag files or a folder from Finder or press `⌘O`. On Android, tap the add-photo button at the top right to select multiple images, take a photo, or pick a folder.
2. **Edit the original.** Open **Pro** on Mac or **Adjust** on Android. Try adding +0.3 EV, reducing highlights slightly, and lifting shadows. Select a parameter value to enter a precise number.
3. **Compare the result.** Hold Space on Mac or press and hold the unzoomed photo on Android. In split view, drag the divider to compare the same area before and after editing.
4. **Keep two versions.** Save a snapshot for the current photo. To reuse the settings on other photos, save a personal look or copy and paste the edits.
5. **Export a copy.** Press `⌘S` on Mac or tap **Export** on Android. Choose the format and size. Zooming and panning affect the preview only and do not crop your export.

**Phone walkthrough · Edit without a preset**

| 1. Tap Adjust | 2. Set +0.3 EV | 3. Add two curve points |
| :---: | :---: | :---: |
| [![A sample photo and the Adjust tab in an empty library](docs/en/phone-start.jpg)](docs/en/phone-start.jpg) | [![Exposure slider and value set to 0.3](docs/en/phone-adjust.jpg)](docs/en/phone-adjust.jpg) | [![Two control points on the composite RGB curve](docs/en/phone-curves.jpg)](docs/en/phone-curves.jpg) |

Lower the point near the bottom left and raise the one near the top right. Shadows deepen and highlights brighten. Tap Undo to compare this step.

## Feature comparison

**Editing a large image?** The 4096-pixel long-edge limit applies to Android working copies. Mac normally limits the preview to 2800 pixels. Press `⌘1` to load actual pixels and choose **Original** as the export size to retain the source dimensions.

| Feature | Mac | Android |
| --- | --- | --- |
| Import | Files, multiple selection, Finder drag and drop, folders including subfolders | Photo library, camera, or folders, up to 30 images per import |
| Image formats | JPEG, PNG, HEIC, TIFF, and other system-supported formats | JPEG, PNG, WebP, HEIC, and other formats supported by the device |
| RAW / NEF | RAW development for cameras supported by macOS | Develop RAW files on Mac first |
| Light and color | Exposure, contrast, highlights, shadows, warmth, tint, saturation, vibrance | Same controls |
| Effects and curves | Grain, vignette, fade, composite RGB and individual channel curves | Same tools, with touch controls for curves |
| Inspection | Histogram, EXIF, 100% actual pixels, zoom and pan | Double-tap zoom, pinch, one-finger pan, full screen |
| Library and history | Pin and favorite photos or looks, filter search, recent looks, undo, redo, snapshots | Same tools. Hold a photo name or filter to pin it |
| Personal looks | Save, group, rename, delete, import, export | Save, import, and share through the system |
| Batch processing | Sync edits, batch undo, output folder, naming rules, dimensions, quality, reusable export settings | Sync selected photos, save multiple images to the gallery, set dimensions and JPEG quality |
| Photo export | JPEG, PNG, TIFF | JPEG, PNG, share the current photo |
| Interface | Simplified Chinese and English, themes, adjustable side panels and filmstrip, Dock icons | Simplified Chinese and English, accent color, adjustable filmstrip height |

### RAW and precise controls on Mac

| 1. Check the source | 2. Set white balance | 3. Refine the curve |
| :---: | :---: | :---: |
| [![Photo Info for a 6048 × 4024 Nikon Z6 NEF, including lens and exposure data](docs/en/panel-info.png)](docs/en/panel-info.png) | [![Histogram and RAW controls with exposure at +0.3 EV and temperature at 5300 K](docs/en/panel-raw.png)](docs/en/panel-raw.png) | [![Effects, composite RGB curve and Save as Personal Filter](docs/en/panel-curve.png)](docs/en/panel-curve.png) |

The Z6 NEF shown here was exported at **6048 × 4024**. The Mac processing pipeline guards against dimensions above 100,000 pixels per side or 160 megapixels in total. These are safety checks. Memory, decoder support, and output format also affect practical limits.

- Supported RAW files, including compatible Nikon NEF files, enter a 32-bit floating-point workflow after system decoding. Exposure and white balance are applied before grading and filter processing. Highlight recovery is available for some cameras. Support depends on your macOS version, camera model, and RAW compression mode.
- Export RAW edits as 16-bit PNG or TIFF, or 8-bit JPEG. Ordinary images use an 8-bit workflow. Images are exported in sRGB without copying the original EXIF. Keep your source files.
- Double-click a slider to reset it. Hold `Option` while dragging for finer control. Toggle adjustment groups individually to compare their effects. Resetting professional adjustments preserves the selected filter and its strength.
- Double-click the main photo to switch between Fit and 100%. Drag to pan while zoomed in. Drag the side dividers to resize the panels or double-click to collapse them. A taller filmstrip shows more rows. Double-click its divider to restore the default height.

<details>
<summary>See split comparison on Mac</summary>

[![Original color on the left and a monochrome look on the right](docs/en/mac-compare.jpg)](docs/en/mac-compare.jpg)

Press `C` and drag the white divider. Compare the detail along the ridge and in the reflections on the water.

</details>

### Android image handling and gestures

| Drag the divider | Pan at 2× | Restore a version |
| :---: | :---: | :---: |
| [![Phone comparison of the original and a monochrome look](docs/en/phone-compare.jpg)](docs/en/phone-compare.jpg) | [![The top-left indicator reads 2.0×](docs/en/phone-zoom.jpg)](docs/en/phone-zoom.jpg) | [![Warm dusk and Silver lake saved for the same photo](docs/en/phone-versions.jpg)](docs/en/phone-versions.jpg) |

- Import creates a local JPEG working copy with a maximum long edge of 4096 pixels. Transparency is discarded. Exporting a PNG cannot restore lost detail, transparency, or RAW data.
- Double-tap to zoom in or return to Fit. Pinch to zoom between 1× and 6×. Lift either finger and keep dragging with the remaining finger. When zoomed in during split view, drag the divider to reposition it or drag elsewhere to pan.
- Drag the handle above the filmstrip vertically. Rows rearrange when you release it. Swipe horizontally to change pages. Under **Adjust**, tap a value for precise entry or hold a parameter icon to reset it.
- Save an 8-bit JPEG or PNG. Choose a maximum long edge of 1280, 2048, 3072, or 4096 pixels. Smaller photos are not enlarged. Exports omit the original location metadata.

## Filter resources

These links open independent websites. LumaFilm does not automatically fetch or sync filters, or sign you in to either site.

| Website | What you can do |
| --- | --- |
| [NikonPC](https://nikonpc.com/) | Browse or edit Picture Controls, use **Download** to save an available file, then import it into LumaFilm. |
| [Nikon Imaging Cloud · China recipe gallery](https://imagingcloud.nikon.com.cn/recipe/release/?bookId=01HXDNNTHY1AZ6RVMMXSXY3BTK) | Explore creator examples and imaging recipes. Some require a Nikon account and a compatible camera and are available only through camera sync. A webpage or sample photo cannot be imported as an NP3 file. |

Check the source and usage rights of each file, especially for paid work or preset sharing. LumaFilm is independent of both sites.

### Download presets with the optional script

[Download sync_presets.py](scripts/sync_presets.py) · Runs on macOS, Windows, or Linux with Python 3.9 or newer. No third-party packages are needed. Run the script on your computer. It does not require Python on your phone or change the app library automatically.

**To get both NikonPC files and importable IC looks**, save the script to your Downloads folder. On GitHub, use **Download raw file**. If using the Mac disk image, copy `scripts/sync_presets.py` into Downloads first. Open a terminal and run the commands for your system.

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

If you downloaded the whole project, run `python3 scripts/sync_presets.py --with-community` from its root. Replace `python3` with `py -3` on Windows. Quote paths that contain spaces.

**Why use `--with-community`?** The default mode only reads public data from NikonPC, including its newer catalog, and Nikon Imaging Cloud. NikonPC offers importable files. Public IC recipe pages typically show only part of the settings. This optional flag also downloads the [Nikon-Recipes community archive](https://github.com/shouryan01/Nikon-Recipes), matches NP3 files by internal name, base mode, and published controls, and creates local `.lumafilm` adaptations with an `IC ` prefix. Unpublished curve points and color zones cannot be independently verified. The result may differ from camera JPEGs.

| Goal | Command from the script directory |
| --- | --- |
| List the catalogs without downloading individual looks | `python3 sync_presets.py --list-only` |
| Use only the two sites for NikonPC files and public IC settings | `python3 sync_presets.py` |
| Download only NikonPC | `python3 sync_presets.py --source nikonpc` |
| Get IC recipes and match community NP3 files | `python3 sync_presets.py --source ic --with-community` |
| Use an existing Nikon-Recipes ZIP, still fetching IC details online | `python3 sync_presets.py --source ic --ic-zip "Nikon-Recipes-main.zip"` |
| Test three items from each catalog and choose a destination | `python3 sync_presets.py --limit 3 --output "./LumaFilm-Presets"` |

The default destination is `Downloads/LumaFilm-Presets` in your home directory. Each run creates a timestamped folder and prints its path. The first download can take several minutes. After an interruption, run the same command with the same output folder to reuse validated files. Use `--refresh` to bypass the cache. If a site denies access or rate-limits requests, the script stops requesting that host for this run. Try again later.

| Output | What to do |
| --- | --- |
| `Import/NikonPC/` | Import the Nikon preset files here, including `.NCP` and `.NP2`. |
| `Import/IC/` | Import these `.lumafilm` files first. Search for `IC ` in the app. |
| `Originals/IC/` | Unmodified community NP3 backups. The internal names may lack the IC prefix. Avoid importing both versions of the same preset. |
| `Parameters/` | Public JSON settings for reference. These cannot be imported directly. |
| `index.csv` and `unavailable.csv` | All entries and skipped items. Check the `source_url`, `community_url`, `status`, and `notes` columns. |

Folders appear only when files are available. The full test produced **180 NikonPC files and 136 IC adaptations**. For 18 IC files marked `matched-components`, Quick Sharp was unset instead of zero, while individual sharpening controls and other comparable values matched. One NikonPC entry lacked a base mode, nine IC recipes had no matching file, and six IC recipes had conflicting settings. These entries were excluded from the import folders. Counts can change as the sites update.

### Import the downloaded files into LumaFilm

**Mac**

1. Open LumaFilm Community and press `⇧⌘O`, or open **Filters** in the sidebar and choose **Import**.
2. Go to the new timestamped folder and open `Import/NikonPC`. Select individual files or press `⌘A` to select all, then open them. You can also drag multiple preset files into the app.
3. Repeat for `Import/IC`. Select the actual files inside each folder. Folders, CSV reports, and JSON settings are not presets.
4. Look under **Imported** for Nikon files and **Personal** for IC adaptations. Choose a photo and click a thumbnail. Hold Space to compare the original.

[![Imported IC looks on Mac with a sidebar search and two filmstrip rows in Personal](docs/en/mac-import.jpg)](docs/en/mac-import.jpg)

This example uses a subset of files. Search for `IC` in the sidebar, choose **Personal** below the photo, and drag the filmstrip up to compare more rows.

**Android**

1. Transfer selected files to **Downloads** on your phone using a file-transfer utility, cloud storage, or a message attachment. Send them as files. Extract any ZIP archive first.
2. Open LumaFilm Community and tap **Import a preset** on the empty library screen, or choose **Settings → Import look**.
3. In the system file picker, open **Downloads** and select a file from `Import/NikonPC` or `Import/IC`. Android imports one preset at a time. Start with a few favorites.
4. The app applies the imported look to the current photo. Under **Filters**, check **Imported** or **My looks**. If necessary, switch to **All** and clear search and favorites filters.

The script connects only when launched. It does not read your photo library or require account credentials or cookies. Follow the terms of each source. Downloading a file does not grant redistribution or commercial rights. Keep downloaded files, caches, and personal presets out of public repositories.

| Import or search | Apply in My looks | Select more photos |
| :---: | :---: | :---: |
| [![Filter library with search, import, save and external resources](docs/en/phone-library.jpg)](docs/en/phone-library.jpg) | [![Original and five imported IC looks in the phone filmstrip](docs/en/phone-looks.jpg)](docs/en/phone-looks.jpg) | [![Three photos selected with Sync edits and Export selected available](docs/en/phone-select.jpg)](docs/en/phone-select.jpg) |

### Supported formats and sharing

- **Supported formats** — Both apps read Nikon NCP, NP2, NP3, Cube LUTs (`.cube`), and LumaFilm looks (`.lumafilm`). Complex color zones, camera-specific effects, and RAW parameters may not transfer fully. Results can differ from in-camera JPEGs or NX Studio.
- **Moving between devices** — Prefer `.lumafilm`. It carries the base look, strength, and adjustments without the source photo. For cross-platform LUTs, use a 3D grid with 2–64 points per axis and a standard 0–1 input range. Android accepts individual preset files up to 16 MB. Mac also supports 1D and larger 3D LUTs.
- **Cube export** — Mac can export a 33-point-per-axis 3D LUT for other color tools. A color table cannot fully reproduce RAW processing, sharpening, grain, or vignetting. The apps do not download camera presets or write presets to a camera.
- **Thumbnail modes** — **As Applied** includes current adjustments when comparing ordinary filters. **Preset Only** previews the look on its own. Personal looks with saved adjustments use their own settings.

**Snapshot or preset?** A snapshot saves a version of one photo. Export a preset to reuse the look on other photos or devices.

| One photo · Edit Snapshots | Reuse a look · Export Preset |
| :---: | :---: |
| [![Two saved versions with Restore buttons on Mac](docs/en/mac-snapshots.png)](docs/en/mac-snapshots.png) | [![Mac preset export with LumaFilm and Cube LUT options](docs/en/mac-preset.png)](docs/en/mac-preset.png) |

## Batch editing

Edit a reference photo first, then select the others. **Sync edits changes the selected photos' editing settings. Batch export can use each photo's existing settings without syncing.** Save snapshots of important versions before syncing.

**Mac** — Hold `⌘` to select individual photos or `⇧` to select a range. Press `⌘A` for all photos in the current list. After syncing, use **Photos → Undo Last Batch Edit** to restore photos you have not edited separately since. Choose a folder, starting number, and naming template such as `{index}_{name}_{filter}`. Duplicate names receive a sequence suffix. Save frequently used output settings for reuse.

**Android** — In **Photos**, check the circles or tap **All**. With **Favorites only** active, selecting all includes only visible favorites. **Sync edits** copies the current photo's settings. **Export selected** saves the selection one image at a time. Stopping does not remove completed exports. If one image fails, processing continues and the app reports the result.

[![Three photos selected in the Mac sidebar, with Sync Edits and Batch Export below](docs/en/mac-selection.jpg)](docs/en/mac-selection.jpg)

Here **Daybreak** is the reference and three photos are selected. Choose **Batch Export** directly to keep their different looks.

| Single · Original size | Batch · Choose a folder |
| :---: | :---: |
| [![Image dimensions, file type and quality for one export](docs/en/mac-save.png)](docs/en/mac-save.png) | [![Choose the output folder, file name pattern and image size for three photos](docs/en/mac-batch.png)](docs/en/mac-batch.png) |

## Mac keyboard shortcuts

| Action | Shortcut |
| --- | --- |
| Import photos / folders / presets | `⌘O` / `⌥⌘O` / `⇧⌘O` |
| Toggle Filters and Pro | `⌘E` |
| Previous or next photo / filter | `↑ ↓` / `← →` |
| Original / split comparison / focus mode | Hold Space / `C` / Return |
| Actual pixels / Fit | `⌘1` / `⌘0` |
| Undo / redo | `⌘Z` / `⇧⌘Z` |
| Copy / paste edits in Pro | `⌘C` / `⌘V` |
| Save a personal look in Pro / export a preset | `⇧⌘S` / `⇧⌘E` |
| Export photos | `⌘S` |
| Show keyboard shortcuts | `⇧⌘/` |

## Local data and troubleshooting

**Where are my photos?** Mac stores file paths and edits. Removing a photo from the list leaves the original intact. If an external drive was offline, reconnect it and reimport the file at its original path. Android keeps working copies in private app storage. Export your finished images and personal looks before clearing app data, uninstalling, or changing devices. Neither app provides cloud backup.

**Why does a filter look different or appear to be missing?** Clear the search and favorites filters, select **All**, and check the strength and manual settings. If you only have a sample image or webpage, obtain a preset file you have permission to use. Camera color rendering, white balance, and display settings can affect the result.

**Why can't I export a full-resolution NEF on my phone?** Android edits a working copy. Use the original file on Mac for RAW white balance, full resolution, or 16-bit output.

**What should I include in a bug report?** Share your app and OS versions, device model, file format, and steps to reproduce. A redacted screenshot helps. Avoid publishing private photos, location data, or complete logs containing account information.

## Usage rights

LumaFilm is independently maintained by [SunVictor23](https://github.com/SunVictor23).

**Commercial photography and paid retouching are allowed.** Individuals, photographers, studios, and businesses can edit photos they have rights to use, deliver client work, sell finished images, and create advertising and product photography. The developer does not require credit on finished images or a share of the proceeds.

**Commercializing the software or code itself requires prior written permission from the rights holder.** This includes rebranding for resale, paid redistribution or bundling, advertising inside the software, integration into commercial products, and selling access to the software, online editing services, or APIs. Unmodified installers may be shared free of charge for noncommercial purposes with all notices intact.

The applications are distributed as binaries only. The separate preset script may be read, modified, and shared free of charge for noncommercial purposes with its notice intact. See the script header for details. Third-party components, photos, and external filters retain their own licenses. See the terms and credits in the app settings.

## Support LumaFilm

LumaFilm is an independently developed and maintained free photo editor. All features are available without ads, subscriptions, or paid upgrades.

If you enjoy LumaFilm, you can support it by starring the project, [opening an issue](https://github.com/SunVictor23/LumaFilm/issues), reporting a bug, or sharing your experience. You can also choose to buy the developer a coffee ☕

Tips are entirely voluntary. They do not purchase software or services, additional features, filters, priority support, or exclusive benefits. Everyone receives the same features and updates regardless of whether they tip.
