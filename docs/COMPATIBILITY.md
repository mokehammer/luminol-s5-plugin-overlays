# 兼容性、依赖与已知问题

## 基线与硬件

| 项目 | 条件 |
| --- | --- |
| 目标相机 | Panasonic LUMIX DC-S5 / DC-S5D（MC801 平台） |
| 固件 | V2.90；原厂指令指纹/函数地址按此版本定义 |
| 插件运行时 | LumiMod/Luminol c954 的 S5P3 ABI v3 Core |
| 硬件 FPU/ABI | Cortex-A7 NEON-VFPv4、Thumb-2、softfp；构建器拒绝不安全的 hard-float/BLX |
| 非目标 | 其它型号/固件（如 S5II）、旧 ABI v2/S5P1 Core、未核对的新版 Luminol |

硬件型号差异提醒：PR #80 的实机证据来自作者的 DC-S5D；本机是 DC-S5。相同固件指纹只说明代码位置匹配，不代替具体机型的实机验证。

## 依赖矩阵

| 插件 | 额外源码依赖 | Core 依赖 | 配置/固件依赖 |
| --- | --- | --- | --- |
| LUT17 r8 | 官方 c954 `sdk/include`、`common/s5_photo_cdu.h` 等 | 官方 c954 即可；不改 Core | 同官方 LUT17；LUT 资产用户自备 |
| LUMIX Lab + Flow | 官方 c954 `plugins/lumixlab_inc/*`、`common/s5_common.h`、`s5_devlink.h` | 官方 c954 | Flow 用 USB-C；LUMIX Lab 的 BLE/Wi-Fi AP 需 **NET 底座**，该固件不在本仓库中 |
| hzoom v2.7 | 本包附带 `hzoom_inc/s5_hzoom_logic.h`、官方 c954 头文件 | 官方 c954 | 插件默认关闭，用户按菜单启用 |
| mp4l v3 | 官方 `common/s5_bits.h` | 官方 c954 | 与 v_patch 共载时顺序 v_patch 在前；只有低码率功能 |
| fmtfac 遗留 | 本包 `fmtfac_shell.h` | **必须自建带三址豁免的自定义 Core**；官方 c954 会拒绝 | 不建议普通使用；需高风险备份与明确知情 |
| hrexp-deferred | 官方 `generated/s5_redlines.h` 等 | c954 + S5SchedSvc | WIP；仅高分辨率 DC-S5 V2.90，不与旧 highres 并用 |
| lvcnd-pr80 | 官方 `common/s5_common.h` 等 | c954 ABI v3 + 可选 Heap | 实时视图合成；可选17-bit约10.5MiB堆分配，受现存插件占用影响 |

## 冲突与共存

- LUT17：若改版 Core 或其它插件同时改写了 LUT17 的内部函数/数据结构，不保证兼容；本包针对官方 c954 的 `lut17.c`。
- LUMIX Lab：使用多个 09_postboot5/PTP hook；与 DevLink、HID 等共用 USB 时行为以当前 c954 代码为准。Flow 与普通 LUMIX Lab 共用 DC-S9 USB 身份，关闭 Flow 回到 Lab/USB 模式。
- hzoom：8 个纯 `hook_bl` 与 v_patch/lut17/hdrgm/wfm/flash 的常规组合由上游设计为可共存；本包没有对每条组合在本机重测。
- mp4l：遵循上游顺序 v_patch 先、mp4l 后；被 v_patch 主动提升的 5.9K 模式不应期待 mp4l 覆盖。
- fmtfac：本地 c954 保护红线覆盖其3个VFS调用点，只能通过非官方自定义 Core 放行；本包不把它放进 overlay。
- hrexp/lvcnd：按原代码分别只面向高分辨率/实时视图合成，不应同时用旧版 `highres.s5p` 或改写同址的插件；未做全组合验证。

## 已知问题与安全边界

1. **LUT17 高速电子快门连拍卡顿/稳定性**：已有问题，r8 未修热路径；双 LUT 更重。只在可接受的拍摄节奏使用。
2. **LUMIX Lab BLE/Wi-Fi不保证开箱即通**：需要原厂蓝牙关闭、NET 底座、手机权限/清理缓存等；本包无已验证的端到端无线测试。不要把日志中“ADV入队”当作实际广播成功。Wi-Fi 密码长行可能被省略，c954 Core 可按 `DISP` 看完整内容。
3. **fmtfac**：社区自定义 Core 放开了原厂保护，可能有 VFS/文件损坏风险；不是普通稳定发行件。
4. **hrexp**：忙保护、延后初始化、实机曝光均未完成验证；真实风险包括高分辨率合成卡住、极端曝光/ISO成片不稳定。
5. **lvcnd**：上游数据是另一台同固件系列机身；本机无最终验收。高光先剪切后白平衡偏品红为作者明示物理限制；堆不足会回落14-bit。
6. **通用**：任何修改运行中的相机代码的插件都不是官方保修范围。避免用于唯一副本/不可重拍拍摄；升级插件前备份原卡文件和KV，出现异常关机拔卡回退。

## 状态含义

- `hardware-confirmed`：有用户实际使用后明确确认的关键行为；只对应 README 中列出的范围，不是完整测试矩阵。
- `built-installed` / `built`：本包二进制已在 c954 上构建（有需要者曾安装/观测到部分运行证据）；没有完整最终功能验收。
- `legacy-unsafe`：依赖非官方 Core 豁免或不推荐直接使用。
- `experimental`：非稳定成品或第三方 PR 原样参考，验证有限。