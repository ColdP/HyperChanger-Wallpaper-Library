# HyperChanger Wallpaper Library

> **HyperChanger** 官方云端动态壁纸仓库，为 HyperOS 设备提供可在线浏览、换源下载并自动同步至系统主题壁纸的动态壁纸包。
>
> Official cloud dynamic wallpaper repository for **HyperChanger**, providing categorized live wallpaper packs that can be browsed, downloaded via GitHub or domestic mirrors, and automatically synced to HyperOS ThemeManager.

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
    └── xiaomi18pm_light/            # Xiaomi 18 Pro Max · 光绘 (Light Painting, 5 款)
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

---

## 在 HyperChanger 中使用 / Usage in HyperChanger

1. 打开 **HyperChanger → 锁屏 → 壁纸与外观 → 动态壁纸库**。
2. 点击卡片中的 **云端壁纸** 入口。
3. 可在顶部自由切换下载源（GitHub 直连 / 国内镜像源 / jsDelivr CDN）。
4. 浏览各分类横向列表，点击任意壁纸或分类右侧 **全部下载**，下载完成后会自动同步至系统主题壁纸与锁屏编辑器。

---

## 投稿新壁纸包 / Contributing Wallpaper Packs

请阅读 [docs/wallpaper-pack-spec.md](docs/wallpaper-pack-spec.md) 了解 `index.json`、`pack_meta.json`、`wallpaper_config.json` 字段与视频编码规范，提交 Pull Request 前请运行：

```bash
python scripts/validate_index.py
```
