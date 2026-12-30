# LUT17 双 LUT 叠加与 LUT2 独立工作（r8）

## 结论与适用范围

- **目标**：Luminol c954 ABI v3、DC-S5/DC-S5D MC801 V2.90；不要求改版 Core。
- **来源**：上游官方 c954 `plugins/lut17.c` + LumiMod/Luminol PR #84（作者 `zwx3143384922`，旧基线 head `87df297c…`，原始 PR 使用旧插件格式）。本仓库是在 c954 ABI v3 上的适配与本机修复，不是 PR 作者原始发布件。
- **实机状态**：用户确认“**LUT2单独有效，叠加和强度也正常**”；OFF 状态和两档强度重启恢复也已确认。

## 本版本的功能

- 两张 LUT 各自强度和合成后总强度：`A'(x)=lerp(x,A(x),α1)`，`B'(y)=lerp(y,B(y),α2)`，合成 `B'(A'(x))` 后再按总强度与原图混合；合成结果供 JPEG/RW2 及预览使用。
- **r8 关键修复**：LUT1 关闭且已选 LUT2 时，LUT2 独立加载并生效，不再被 `MODE_OFF` 早退拦住；两档都开时仍为双 LUT 叠加；两档都关才直通。HUD、EXIF 与风格门控使用实际生效的 LUT。
- r5–r7 保留：快捷菜单/菜单修改显式持久化 `active_lut`、启用位、两个阶段强度与总强度，并在 uiTSK 定时器延迟合并 `kv_flush`；新增独立 `s_restore_pending`，在 `on_config_ready` 配置回放后强制恢复，避免此前被 `_ui.60` 回放提前消费导致重启回到第一张 LUT。
- r4 保留：修复快捷浮层选择阶段强度时传 `ctx=0` 导致左右键无效，固定用目标阶段强度的全局变量。

## 文件

| 文件 | 说明 |
| --- | --- |
| `source/lut17.c` | 完整可覆盖源码（273,964 B，SHA-256 `8eeed84bbf52084d152331e956e58cb8af683495761c292e78cd19a330f15c53`） |
| `dist/lut17.s5p` | c954 构建产物：70,660 B，SHA-256 `b32a68de86c4e81dee3180e09a342310f316013ce3258bffd25e15451fde5def`；payload 66,752 B、BSS 20,160 B、relocs 969、max_stack 384 B |
| `patches/against-upstream-c954.patch` | 相对官方 c954 `plugins/lut17.c` 的完整差异；包含 PR #84 移植与 r4–r8 本地修复 |

构建：c954 上 GATES 1–3 通过；本次构建记录在插件历史交付中。未运行本机 QEMU（环境没有 `qemu-system-arm`）；r8 结论来自用户实机。

## 已知限制

- **高速连拍**：LUT17 开启时电子快门高速连拍卡顿是既有负载问题，双 LUT 更重。r8 只修功能和持久化，未改合成热路径，不保证高速连拍流畅。
- 仅针对 Luminol c954 的 LUT17 结构；若合入其他重构过 LUT17 的分支需重新检查接口。
- 上游许可：MIT，Copyright (c) 2026 LumiMod；PR #84 原作者见根目录 `THIRD_PARTY_NOTICES.md`。
