# 动态壁纸包开发规范 / Dynamic Wallpaper Pack Development Specification

> 本规范适用于 **HyperChanger 动态壁纸库**（`DynamicWallpaperLibrary`），支持打包导入、自定义分组同步至系统主题壁纸（`com.android.thememanager`），以及导出分享 ZIP 扩展包。
>
> This specification applies to the **HyperChanger Dynamic Wallpaper Library** (`DynamicWallpaperLibrary`), covering ZIP packaging, importing, custom group synchronization to ThemeManager (`com.android.thememanager`), and shareable ZIP export.

---

## 1. 支持的 ZIP 包形态 / Supported ZIP Formats

导入器（`DynamicWallpaperLibrary.importPackZip`）按以下优先级自动识别压缩包内容：
The importer (`DynamicWallpaperLibrary.importPackZip`) detects archive contents in the following order:

1. **完整规范包（推荐）/ Full Standard Pack (Recommended)**
   包含 `pack_meta.json`（可选附带 `wallpaper_config.json`）。支持完整的标题、副标题、来源设备、主题色、全关键帧标记与全屏息屏显示（Fullscreen AOD）属性。
   Contains `pack_meta.json` (optionally alongside `wallpaper_config.json`). Preserves full metadata including title, subtitle, source device, accent color, all-keyframe flag, and Fullscreen AOD support.

2. **主题壁纸兼容包 / ThemeManager-Compatible Pack**
   仅包含 `wallpaper_config.json`（与小米官方 `wallpaper_group/*` 结构一致）。适合直接移植或复用官方/第三方主题壁纸包。
   Contains only `wallpaper_config.json` (matching Xiaomi's `wallpaper_group/*` schema). Suitable for porting or reusing stock/third-party wallpaper groups.

3. **纯视频包（兜底）/ Raw Video Bundle (Fallback)**
   压缩包内无任何 JSON 配置时，会递归收集所有 `.mp4` / `.mov` / `.mkv` 文件，自动合并为一个自定义分组；若同目录存在同名 `.jpg` 或 `.png`，则自动作为封面，否则从视频第 0 帧提取。
   If no JSON config exists, all `.mp4` / `.mov` / `.mkv` files are recursively collected into a single custom group. Sibling `.jpg` / `.png` files with the same base name are used as covers; otherwise a cover frame is extracted from the video.

> 单个压缩包内允许包含 **多个壁纸包目录**（最大扫描深度 `maxDepth = 4`），导入时每个含 `pack_meta.json` 或 `wallpaper_config.json` 的目录都会生成一个独立的自定义分组。
>
> A single ZIP archive may contain **multiple pack directories** (scanned up to `maxDepth = 4`). Each directory with `pack_meta.json` or `wallpaper_config.json` becomes a separate custom group.

---

## 2. 目录结构与安全约束 / Directory Layout & Security Rules

### 推荐目录结构 / Recommended Layout

```text
my_dynamic_pack.zip
└── my_pack/
    ├── pack_meta.json          # 推荐：HyperChanger 扩展元数据 / Recommended: HyperChanger metadata
    ├── wallpaper_config.json   # 推荐：主题壁纸兼容配置 / Recommended: ThemeManager config
    ├── clip_01.mp4             # 动态壁纸视频 / Dynamic wallpaper video
    ├── clip_01.jpg             # 静态封面图 / Static preview cover
    ├── clip_02.mp4
    └── clip_02.jpg
```

### 安全与路径约束 / Security & Path Constraints

- 所有 ZIP 条目路径**不得**以 `/` 开头，**不得**包含 `../` 或 `..\`（导入器会做 `canonicalPath` 越界校验并直接拒绝）。
  ZIP entry paths **must not** start with `/` or contain `../` or `..\` (enforced via `canonicalPath` validation).
- JSON 内的媒体文件路径请使用**相对路径**（如 `"clip_01.mp4"` 或 `"./clip_01.mp4"`），确保壁纸包可移植。
  Use **relative paths** (e.g., `"clip_01.mp4"` or `"./clip_01.mp4"`) inside JSON files to keep packs portable.
- 文件名建议使用小写字母、数字、下划线（`a-z0-9._-`），避免空格和特殊字符。
  Prefer ASCII lowercase letters, digits, dots, underscores, and hyphens (`a-z0-9._-`) for filenames.
- 分组 ID 清洗规则：`sanitizeId(raw)` 会转为小写、将非法字符替换为 `_` 并截断至 `36` 字符；导入时自动添加 `imp_`（ZIP）或 `grp_`（手动新建）前缀以及时间戳后缀以避免冲突。
  Group IDs are sanitized to lowercase `[a-z0-9._-]` (max `36` chars) and prefixed with `imp_` (ZIP import) or `grp_` (manual group) plus a timestamp suffix to prevent collisions.

---

## 3. 配置文件字段规范 / Configuration Schema Reference

### 3.1 `pack_meta.json`

HyperChanger 动态壁纸库的主元数据文件（导出的 ZIP 包会自动生成此文件）。
Primary metadata file for HyperChanger's library (automatically generated on ZIP export).

| 字段 / Field | 类型 / Type | 必填 / Required | 默认值 / Default | 说明 / Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `string` | 否 / No | 目录名 / dir name | 壁纸包逻辑 ID。导入时会被重新分配 `imp_<sanitized>_<ts>`。<br>Logical pack ID. Re-assigned as `imp_<sanitized>_<ts>` on import. |
| `defaultTitle` | `string` | 是 / Yes | `wallpaper_config.title` 或目录名 | 在模块壁纸库和系统主题壁纸 App 中显示的分组名称（建议 ≤ 48 字符）。<br>Group title shown in both the module library and ThemeManager (recommended ≤ 48 chars). |
| `defaultSubtitle` | `string` | 否 / No | `""` | 分组副标题（如作者、机型来源）。<br>Group subtitle (e.g., author or source device). |
| `sourceDevice` | `string` | 否 / No | `"ZIP Import"` | 来源机型标识（如 `"Xiaomi 18 Pro Max"`）。<br>Source device label. |
| `isCmfDynamic` | `boolean` | 否 / No | `false`（若含 `defaultCmfColor` 则为 `true`） | 是否为 CMF 机身配色联动动态壁纸包。<br>Whether this pack is a CMF color-linked dynamic wallpaper set. |
| `defaultCmfColor` | `string` | 否 / No | `""` | 默认 CMF 色号（如 `"DB"`、`"WH"`、`"PK"`、`"CY"`、`"BK"`）。<br>Default CMF color code. |
| `supportFullScreenAod` | `boolean` | 否 / No | `true` | 分组是否声明支持全屏息屏显示（AOD）。<br>Whether the group declares Fullscreen AOD support. |
| `createdAt` | `number` | 否 / No | 当前时间戳 / now | 分组创建时间戳（毫秒），用于自定义分组排序。<br>Creation timestamp (ms) used for sorting custom groups. |
| `entries` | `array` | 是 / Yes | `[]` | 壁纸条目数组（空数组合法，用于保留用户新建的空分组）。<br>Array of wallpaper entries (empty array allowed for empty custom groups). |

#### `entries[]` 单条字段 / Entry Object

| 字段 / Field | 类型 / Type | 必填 / Required | 默认值 / Default | 说明 / Description |
| :--- | :--- | :--- | :--- | :--- |
| `key` | `string` | 否 / No | `cmf` 小写或视频文件名 | 条目在分组内的唯一键。<br>Unique entry key within the pack. |
| `defaultTitle` | `string` | 否 / No | `<title> · <cmf>` 或文件名 | 条目显示名称。<br>Display title of the wallpaper entry. |
| `videoFile` | `string` | 是 / Yes | — | 相对视频文件名（兼容 `videoPath`）。<br>Relative video filename (also accepts `videoPath`). |
| `previewFile` | `string` | 否 / No | 自动推导或首帧抽取 | 相对封面文件名（依次回退读取 `previewPath` / `thumbPath` / `originPath` / 同名 `.jpg`/`.png`）。<br>Relative cover filename (falls back through `previewPath`, `thumbPath`, `originPath`, then sibling `.jpg`/`.png`). |
| `cmf` | `string` | 否 / No | `""` | 可选的 CMF 色号（两位大写字母，如 `"DB"`）。<br>Optional 2-letter uppercase CMF code. |
| `accentHex` | `string` | 否 / No | 自动从封面取色 | `#RRGGBB` 主题色，用于模块 UI 卡片点缀。<br>`#RRGGBB` accent color for module UI badges/cards. |
| `allKeyFrame` | `boolean` 或 `0/1` | 否 / No | `false` | 标记该视频是否为**全关键帧（All-I）**编码。为 `true`/`1` 时，模块会向 `MiWallpaper` 传递 `all_key_frame=1`。<br>Indicates whether the video uses **all-keyframe (All-I)** encoding. Sends `all_key_frame=1` to `MiWallpaper` when true. |
| `supportFullScreenAod` | `boolean` | 否 / No | 继承分组值 | 单条壁纸的全屏息屏显示支持标记。<br>Per-entry Fullscreen AOD support flag. |
| `width` / `height` / `fps` / `durationMs` | `number` | 否 / No | 自动探测 | 视频规格元数据；导入时会通过 `MediaMetadataRetriever` 实测覆盖。<br>Video metadata; re-probed automatically on import via `MediaMetadataRetriever`. |
| `sha1` | `string` | 否 / No | 自动计算 | 视频文件 SHA-1 校验值（小写十六进制），用于增量下发指纹对比。<br>Lowercase hex SHA-1 digest of the video file used for staging fingerprints. |

#### 示例 / Example `pack_meta.json`

```json
{
  "id": "neon_waves",
  "defaultTitle": "霓虹波纹",
  "defaultSubtitle": "Author · 60fps All-I",
  "sourceDevice": "Custom",
  "isCmfDynamic": false,
  "defaultCmfColor": "",
  "supportFullScreenAod": true,
  "entries": [
    {
      "key": "blue",
      "defaultTitle": "深海蓝",
      "cmf": "",
      "accentHex": "#3B82F6",
      "videoFile": "neon_blue.mp4",
      "previewFile": "neon_blue.jpg",
      "allKeyFrame": true,
      "supportFullScreenAod": true,
      "width": 1120,
      "height": 2436,
      "fps": 60,
      "durationMs": 2000,
      "sha1": "0123456789abcdef0123456789abcdef01234567"
    }
  ]
}
```

---

### 3.2 `wallpaper_config.json`（ThemeManager 兼容格式）

用于兼容系统主题壁纸 App（`com.android.thememanager`）的 `WallpaperLoadHelper.fu4(...)` 解析格式。
Compatible with ThemeManager's `WallpaperLoadHelper.fu4(...)` loader.

```json
{
  "title": "霓虹波纹",
  "cardType": 1,
  "count": 1,
  "slideCount": 1,
  "randomOrder": false,
  "isSupportFullScreenAod": true,
  "wallpapers": [
    {
      "thumbPath": "./neon_blue.jpg",
      "previewPath": "./neon_blue.jpg",
      "originPath": "./neon_blue.jpg",
      "videoPath": "./neon_blue.mp4",
      "sha1": "0123456789abcdef0123456789abcdef01234567",
      "videoType": 0,
      "mattingMode": 0,
      "allKeyFrame": 1,
      "type": "videowallpaper"
    }
  ]
}
```

> **重要实现差异提醒 / Crucial Staging Note (`originPath`)**
>
> 在你打包的可移植 ZIP 中，`originPath` 可以保持为封面图（`./neon_blue.jpg`），与小米官方配置一致。
> 当 HyperChanger **自动下发到系统沙盒**时，会分别生成两份配置：
> - **ThemeManager 沙盒配置**：将 `originPath` 与 `videoPath` 均写为真实 `.mp4` 路径，并补齐 `"isSupportLoop": "true"`，而 `thumbPath` / `previewPath` 仍保留 `.jpg` 封面。这是因为 `VideoInfoUtils.fromResource()` 对无 `onlineId` 的本地资源会直接读取 `Resource.getContentPath()`（即 `originPath`）作为视频路径。
> - **MiWallpaper 沙盒配置**：保持 `originPath` 为 `.jpg`、`videoPath` 为 `.mp4`。
>
> In portable ZIP packages, `originPath` may point to the cover JPG (matching official configs). When HyperChanger **stages packs to system sandboxes**, it generates two separate configs:
> - **ThemeManager config**: sets both `originPath` and `videoPath` to the actual `.mp4` path and adds `"isSupportLoop": "true"`, while keeping `thumbPath`/`previewPath` as the `.jpg` cover. This is required because `VideoInfoUtils.fromResource()` reads `Resource.getContentPath()` (populated from `originPath`) for local resources without an `onlineId`.
> - **MiWallpaper config**: keeps `originPath` as `.jpg` and `videoPath` as `.mp4`.

---

### 3.3 内置壁纸包 `catalog.json`（仅模块源码维护 / Module Source Only）

内置壁纸位于 `app/src/main/assets/dynamic_wallpapers/builtin/`，由 `catalog.json` 索引（`schemaVersion: 1`）：
Built-in packs live under `app/src/main/assets/dynamic_wallpapers/builtin/` and are indexed by `catalog.json` (`schemaVersion: 1`):

- 支持 `titleKey` / `subtitleKey`（用于 `tr(...)` 多语言同步，未提供时回退 `defaultTitle` / `defaultSubtitle`）。
  Supports `titleKey` / `subtitleKey` for `tr(...)` localization, falling back to `defaultTitle` / `defaultSubtitle`.
- **内置隔离规则**：所有 `isBuiltIn = true` 的内置壁纸包（如 Xiaomi 18 Pro Max 的「浮光」`xiaomi18pm_sparkle`、「光绘」`xiaomi18pm_light`）**不参与自定义分组**（不可移动、重命名或删除分组），仅支持控制是否导入到系统主题壁纸以及导出 ZIP。
  **Built-in isolation**: packs with `isBuiltIn = true` (e.g., Xiaomi 18 Pro Max `xiaomi18pm_sparkle` and `xiaomi18pm_light`) **never participate in custom groups** (cannot be moved, renamed, or deleted). Users can only toggle system import and export ZIP archives.

---

## 4. 媒体编码与规格建议 / Media Encoding Guidelines

| 项目 / Item | 推荐规格 / Recommended | 说明 / Notes |
| :--- | :--- | :--- |
| 容器格式 / Container | `.mp4` | 兼容性最佳；导入也支持 `.mov` / `.mkv`。<br>Best compatibility; `.mov`/`.mkv` are also accepted on import. |
| 视频编码 / Codec | H.265 (HEVC) 或 H.264 (AVC) | 优先 `yuv420p` 8-bit；避免特殊 HDR/Dolby Vision Profile 导致部分机型硬解异常。<br>Prefer 8-bit `yuv420p`; avoid non-standard HDR/Dolby Vision profiles for broader hardware decoder support. |
| 关键帧 / GOP | **全关键帧（All-I / `g=1`）**（推荐）或常规 GOP | 若希望支持熄屏/亮屏平滑倒放过渡动画，建议全关键帧编码并设置 `allKeyFrame: true`。<br>For smooth reverse-scrubbing transitions on screen wake/lock, encode All-I (`g=1`) and set `allKeyFrame: true`. |
| 分辨率 / Resolution | 如 `1120×2436` ~ `1440×3200`（竖屏） | 参考 Xiaomi 18 Pro Max 原生规格：`1120×2436`。<br>Reference Xiaomi 18 Pro Max spec: `1120×2436`. |
| 帧率与时长 / FPS & Duration | `60 fps`，`2.0s` – `5.0s` | 建议静音（无音轨），降低体积并避免 `VideoSplitor` 拆分异常。<br>Mute/no-audio tracks recommended to reduce size and avoid audio splitting issues. |
| 封面图 / Cover | `.jpg`（Quality 85–90）或 `.png` | 与视频宽高比一致，用于主题壁纸网格和模块列表快速缩略图加载。<br>Match video aspect ratio for crisp thumbnails in ThemeManager and the module library. |

### FFmpeg 参考转码命令 / FFmpeg Reference Command

```bash
# 生成全关键帧（All-I）HEVC 60fps 静音动态壁纸 / Encode All-I HEVC 60fps silent dynamic wallpaper
ffmpeg -i input.mp4 -an \
  -c:v libx265 -preset slow -crf 20 \
  -pix_fmt yuv420p -x265-params "keyint=1:min-keyint=1:scenecut=0" \
  -movflags +faststart \
  output.mp4

# 抽取首帧作为封面图 / Extract first frame as cover JPG
ffmpeg -i output.mp4 -frames:v 1 -q:v 2 output.jpg
```

---

## 5. 系统分组排序规则 / Group Ordering in ThemeManager

自动下发到 `/storage/emulated/0/Android/data/com.android.thememanager/files/MIUI/wallpaper/hyperchanger_dynamic_wallpapers/` 时，目录名会附加确定性数字前缀，以适配主题壁纸的字典序排序：
When staged to ThemeManager's sandbox directory, folders receive deterministic numeric prefixes so ThemeManager's alphabetical sort displays them in a predictable order:

- 内置壁纸包 / Built-in packs：`00_<packId>`、`01_<packId>`、…
- 用户自定义分组 / Custom user groups：`20_<packId>`、`21_<packId>`、…

每个启用且至少包含 1 个启用条目的分组会在系统主题壁纸 App 中以 `title`（`defaultTitle`）作为独立分组标题显示。
Every enabled group containing at least 1 enabled entry appears in ThemeManager as a distinct group labeled with its `title` (`defaultTitle`).

---

## 6. 发布前自检清单 / Pre-Release Checklist

- [ ] ZIP 内无绝对路径（`/`）与路径穿越（`../`）。/ No leading `/` or `../` entries inside the ZIP.
- [ ] 每个视频均为有效、可解码的 `.mp4`（建议静音、无异常 HDR 标记）。/ Every video is a valid playable `.mp4` (silent recommended).
- [ ] `pack_meta.json` 与 `wallpaper_config.json` 为合法 UTF-8 JSON，文件名大小写与实际文件完全一致。/ Both JSON files are valid UTF-8 and filenames match case-sensitively.
- [ ] 仅在确实为 All-I 编码时将 `allKeyFrame` 设为 `true` / `1`。/ Set `allKeyFrame` to `true` / `1` only when encoded as All-I.
- [ ] 封面图与视频方向、比例一致。/ Cover images match video orientation and aspect ratio.
- [ ] 在 HyperChanger「动态壁纸库」导入后，分组能正确显示并在系统主题壁纸中同步出现。/ After importing into HyperChanger, the group appears cleanly and syncs to ThemeManager.

---

## 7. 云端仓库 `index.json` 索引规范 / Cloud Repository `index.json` Schema

当向云端壁纸仓库（`ColdP/HyperChanger-Wallpaper-Library`）投稿壁纸包时，除在 `packs/<category_id>/` 下放置媒体文件、`pack_meta.json` 和 `wallpaper_config.json` 外，还需在根目录 `index.json` 的 `categories[]` 数组中注册分类条目：

When contributing a pack to `ColdP/HyperChanger-Wallpaper-Library`, place media files, `pack_meta.json`, and `wallpaper_config.json` under `packs/<category_id>/`, and register the category in the root `index.json` under `categories[]`:

- 每个 `categories[]` 对象在 HyperChanger「云端壁纸」界面中渲染为 **一张卡片 + 一条横向滚动行**。
  Each `categories[]` object renders as **one card with one horizontal scrolling row** in HyperChanger's Cloud Wallpapers page.
- `title` / `titleEn` / `titleJa` 与 `subtitle` / `subtitleEn` / `subtitleJa` 用于自动按应用语言显示多语言标题。
  `title`/`titleEn`/`titleJa` and `subtitle`/`subtitleEn`/`subtitleJa` provide localized titles automatically matched to the app language.
- `items[].video` 与 `items[].preview` 必须为相对仓库根目录的安全路径（如 `packs/my_pack/clip_01.mp4`），并填写准确的 `sha1` 与 `sizeBytes`。
  `items[].video` and `items[].preview` must be safe repository-relative paths with accurate `sha1` and `sizeBytes`.
- 提交前执行 `python scripts/validate_index.py` 确保所有文件存在且 SHA-1 与体积校验通过。
  Run `python scripts/validate_index.py` before opening a PR to verify all files, sizes, and SHA-1 digests.
