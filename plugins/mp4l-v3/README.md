# MP4 Lite V0.6.0-v3 — 低码率视频兼容保留件

## 来源

- 文件头注明最初由 `shejicat/Luminol` V0.6.0 移植为 upstream v3 `S5P3` 插件；本仓库把旧官方树 `f1a00ce` 的完整源码与逻辑保留到 c954。
- `source/mp4l.c` 与旧官方树同 SHA-256：`97b1c100a8d459ac4eb880e6af12cf057a211d3dc73807c7fb865babcc0ff06c`（40,766 B）。本包没有重写码率算法；属于兼容保留和 c954 重构建。

## 功能与依赖

- MP4 Lite 低码率总开关：4K/C4K 4:2:0 的 50/35/25/20/15M，以及 5K/6K HEVC 的 100/80/60/50/35/25M；对 RCP 描述符与相关码率/量化参数做缩放，1080p、4:2:2 MOV 原样通过。
- 活跃 4K/C4K/5K/6K Lite 模式提供琥珀色 HUD 提示。
- 与 `v_patch.s5p` 共载时 LIST 顺序应为 `v_patch.s5p` 在前、`mp4l.s5p` 在后；被 `v_patch` 提升的 5.9K 模式由 v_patch 决定。
- 注释注明已移除旧 5.4K Open Gate 槽交换路径，采用 ABI v3 的 `on_deinit`；仅低码率功能范围。

## 产物与验证边界

- `dist/mp4l.s5p`：7,588 B，SHA-256 `351277a82dcde2112d87c604eda31a482453c4bca8d51ddfc25b37fcc2967e`；payload 6,784 B、BSS 12,232 B、relocs 193。
- c954 Gates 1–3 构建通过。没有本地实拍/实机确认的充分记录；请按自己用途先验证码率和文件可播放性。
- 许可：MIT（上游 LumiMod）；算法来源/原作者归属见 `THIRD_PARTY_NOTICES.md`。
