# HyperChanger Wallpaper Library

> **HyperChanger** 官方壁纸库。普通动态壁纸与带「交互」角标的壁纸共用同一个云端目录和本地库。
>
> The official **HyperChanger** library lists live and interactive wallpapers together. Look for the **Interactive** badge in the cloud catalog and local library.

---

## 目录结构 / Repository Structure

```text
HyperChanger-Wallpaper-Library/
├── index.json                       # 云端目录索引（HyperChanger 客户端直接读取）
├── README.md                        # 仓库说明
├── docs/
│   └── wallpaper-pack-spec.md       # 动态壁纸包开发与投稿规范（中英双语）
├── scripts/
│   └── validate_index.py            # 索引、路径与 SHA-1 校验脚本
└── packs/
    ├── xiaomi18pm_sparkle/          # Xiaomi 18 Pro Max · 浮光 (Sparkle, 5 款)
    ├── xiaomi18pm_light/            # Xiaomi 18 Pro Max · 光绘 (Light Painting, 5 款)
    └── persona/                     # 女神异闻录 (Persona, 1 款)
```

---

## 已收录分类 / Included Categories

### 1. 浮光 / Sparkle (`xiaomi18pm_sparkle`)
- **来源机型 / Source**: Xiaomi 18 Pro Max (`OS4.0.100.1.XFRCNXM`)
- **特性 / Specs**: `1120×2436` · `60 FPS` · `2.0s` · HEVC 全关键帧（All-I）· 支持全屏 AOD · CMF 原生联动
- **配色 / Variants**: 靛蓝 (`DB`)、翠白 (`WH`)、霞粉 (`PK`)、绯橙 (`CY`)、曜金 (`BK`)

### 2. 光绘 / Light Painting (`xiaomi18pm_light`)
- **来源机型 / Source**: Xiaomi 18 Pro Max (`OS4.0.100.1.XFRCNXM`)
- **特性 / Specs**: `1120×2436` · `60 FPS` · `2.0s` · HEVC 全关键帧（All-I）· 支持全屏 AOD
- **配色 / Variants**: 蔚蓝 (`Light01`)、碧青 (`Light02`)、紫韵 (`Light03`)、绯红 (`Light04`)、鎏金 (`Light05`)

### 3. 女神异闻录 / Persona (`persona`)

**[Persona 3 Reload](packs/persona/P3R.mp4) · 交互 / Interactive**

<img src="packs/persona/P3R.jpg" alt="Persona 3 Reload" width="210">

- 配套的交互轨道为 1080 × 2338、60 FPS、H.264 全关键帧，包含息屏、锁屏、桌面和状态间过渡。普通播放器只显示 2 秒的锁屏预览。
- The 1080 × 2338, 60 FPS all-intra H.264 track connects the always-on display, lock screen and home screen. A regular player shows the two-second lock screen preview.

---

## 在 HyperChanger 中使用 / Usage in HyperChanger

1. 打开 **HyperChanger → 锁屏 → 壁纸与外观 → 动态壁纸库 → 云端壁纸**，可选择 GitHub、镜像源或 jsDelivr。单张下载或按分类全部下载后，在本地库管理和启用壁纸。
2. 普通动态壁纸可在系统主题壁纸中选用。要使用 P3R，请下载 **女神异闻录 → Persona 3 Reload**，确认动态壁纸导入、分组和该条目都已启用。点开本地卡片即可滑动预览。
3. 使用支持交互壁纸的 HyperChanger 版本，在 LSPosed 中勾选 **息屏与锁屏、主题壁纸、壁纸、系统界面**。重新进入系统 **锁屏搭配 → 交互壁纸**，选中壁纸，编辑后点 **应用**。全屏息屏请选 **和锁屏一致**。
4. 请保留原始 MP4 文件。转码或剪辑可能删除交互数据。删除本地条目前，建议先切换到其他壁纸。

1. Open **HyperChanger → Lock screen → Wallpaper and appearance → Live wallpaper library → Cloud wallpapers**. Choose GitHub, a mirror or jsDelivr. Download one wallpaper or a category, then manage it in the local library.
2. Use Themes for regular live wallpapers. For P3R, download **Persona → Persona 3 Reload**. Enable wallpaper import, the group and the entry. Open the local card to try the swipe preview.
3. With a version of HyperChanger that supports interactive wallpapers, enable **Always-on display and Lock screen, Themes, Wallpaper and System UI** in LSPosed. Reopen **Lock screen styles → Interactive Wallpapers**, select the wallpaper, edit it and tap **Apply**. Choose **Same as lock screen** for full-screen AOD.
4. Keep the original MP4 intact. Transcoding or trimming can remove the interactive data. Switch to another wallpaper before deleting the local entry.

---

## 交互资源格式 / Interactive format

`interactiveType: "persona3-v1"` 标记 P3R 场景。索引的大小和 SHA-1 覆盖整个 MP4，视频参数描述可播放的预览。末尾的 `free` 容器依次存放锁屏、桌面、息屏 JPEG，五个 PNG 图层和联动视频。最后 66 字节为十个大端 32 位长度（含开头的预览）和 `HyperChanger:P3R:v1:bundle`。此格式仅支持已适配的场景。

The `persona3-v1` profile identifies the P3R scene. Size and SHA-1 cover the entire MP4. Video metadata describes the playable preview. The final `free` box holds lock, home and AOD JPEGs, five PNG layers and the linkage video. Its last 66 bytes contain ten big-endian 32-bit lengths (including the leading preview) and `HyperChanger:P3R:v1:bundle`. New scene profiles require client support.

---

## 投稿新壁纸包 / Contributing Wallpaper Packs

请阅读 [docs/wallpaper-pack-spec.md](docs/wallpaper-pack-spec.md) 了解 `index.json`、`pack_meta.json`、`wallpaper_config.json` 字段与视频编码规范，提交 Pull Request 前请运行：

See the [pack specification](docs/wallpaper-pack-spec.md) for metadata and encoding requirements. Run the validator before opening a pull request.

```bash
python scripts/validate_index.py
```
