# Luminol S5 定制插件与适配层（c954）

面向 Panasonic Lumix **DC-S5 / DC-S5D，MC801 V2.90** 的非官方社区插件整理仓库。内容是在 **LumiMod/Luminol `c954cfb`** 基础上做过的适配、升级、缺陷修复、兼容保留及上游 PR 集成记录。

> 免责声明：本项目不是 Panasonic 或 LumiMod 官方发行版，也不代表相关作者为本项目背书。插件会修改相机运行中的代码或状态，请先备份 SD 卡，不要用于不可重拍的拍摄或固件升级。本仓库不包含固件镜像、NAND 写入工具、整卡备份、KV、日志、照片或设备密钥。

## 先看这里：收录了什么、验证到什么程度

| 目录 | 插件 | 来源与我的工作 | 当前状态 |
| --- | --- | --- | --- |
| [`plugins/lut17-dual/`](plugins/lut17-dual/README.md) | `lut17.s5p` 双 LUT 叠加 **r8** | c954 官方 `lut17` + PR #84 思路/实现移植；本地完成 ABI v3 适配、快捷菜单/持久化/启动恢复修复及 LUT2 独立工作 | **已实机确认**：LUT2 单独有效，LUT1+LUT2 叠加、强度和持久化正常；仍有高速连拍负载限制 |
| [`plugins/lumixlab-flow/`](plugins/lumixlab-flow/README.md) | `lumixlab.s5p` LUMIX Lab + **LUMIX Flow** | PR #73（作者 choedak94）三方合并到 c954；保留新版日志门控，配合新 ABI | 构建、安装及 LUMIX Lab USB-C PTP 有实际运行证据；**没有可引用的 LUMIX Flow 最终外接显示验收记录** |
| [`plugins/hzoom-v27/`](plugins/hzoom-v27/README.md) | `hzoom.s5p` **v2.7** | PR #85（作者 LIU-Y-K）提交 `0fcb456` 的源码，在 c954 上重新构建的适配件 | 构建/静态门禁通过；最终 c954 版未记录实机功能验收 |
| [`plugins/mp4l-v3/`](plugins/mp4l-v3/README.md) | `mp4l.s5p` **V0.6.0-v3** | 旧版官方树保留的 MP4 Lite 低码率插件；源码与旧上游 `f1a00ce` 相同，在 c954 重新构建 | 构建通过；主要作为兼容保留件，非本次新算法 |
| [`legacy/fmtfac/`](legacy/fmtfac/README.md) | `fmtfac.s5p` 格式工厂 | 旧版上游源码。恢复原钩子实现并重编译需要**自定义 Core 放行三个 VFS Hook** | **仅作遗留/高风险参考，不纳入主适配层**；依赖未随仓库发布的改版 Core 或自行应用补丁；普通 c954 Core 会拒绝加载 |
| [`experimental/hrexp-deferred/`](experimental/hrexp-deferred/README.md) | `hrexp.s5p` 高分辨率曝光解锁候选 | PR #89 的 c954 适配；本地发现忙保护误拒绝后加入延后初始化探针 | **WIP 实验件，未完成验收**；含临时诊断日志，不应作为稳定成品使用 |
| [`experimental/lvcnd-pr80/`](experimental/lvcnd-pr80/README.md) | `lvcnd.s5p` Live ND | PR #80（作者 CeciliaSong）提交 `cfd0349` **原样导入**；本地只做 c954 构建/安装，不是我们的算法 | 上游在 DC-S5D 上报告实机/ QEMU 通过；本机 DC-S5 尚无最终验收记录，本机也未运行 QEMU |

优先取用：**只推荐有明确实机确认的 `lut17-dual` r8**。其他适配件可按状态自行验证；`legacy/` 与 `experimental/` 不应和稳定件混为一谈。

## 目录结构

```text
luminol-s5-plugin-overlays-20261230/
├── README.md                  # 本文件：范围、来源、使用与构建
├── LICENSE                    # MIT（保留上游版权声明）
├── THIRD_PARTY_NOTICES.md     # 上游项目与各 PR 作者归属
├── manifest.json              # 逐件版本、来源、源码/二进制哈希、状态
├── overlay/                   # 可直接覆盖到官方 c954 的 4 个适配插件（不含 legacy/experimental）
├── plugins/                   # 适配件：完整源码、二进制、来源补丁与说明
├── legacy/fmtfac/             # 需改版 Core 的遗留高风险件与 Core 差异补丁
├── experimental/              # 未验收候选和上游 PR 原样集成
├── scripts/verify_manifest.py # 离线核对每个文件的大小与 SHA-256
├── evidence/                 # 脱敏的 c954 overlay 重建门禁日志
└── docs/
    ├── BUILDING.md            # 从官方 c954 复现构建
    ├── COMPATIBILITY.md       # 适用版本、依赖、已知限制
    ├── VERIFICATION.md        # 实际重建证据与未验证范围
    └── UPLOADING.md           # 上传 GitHub 前的检查与建议
```

每个插件目录都有独立 `README.md`，说明来源、本地修改、哈希、依赖和验收边界。`dist/` 是本次 c954 构建的对应 `.s5p`，`source/` 是完整可覆盖源码，`patches/` 是相对官方 c954 的补丁（仅对有官方同路径基线的插件提供）。

## 快速使用

1. 准备可回退的 SD 卡；只取需要的 `.s5p` 放入 `MODS/`，先保留原文件备份。
2. 首次建议只试 **LUT17 r8**；其他适配件逐件加入 `MODS/LIST.TXT` 并在相机重新启动后从 `全局设置 → 插件管理` 核对加载状态。
3. `legacy/fmtfac` **不要**直接装到普通 c954 Core；`experimental/` 不是稳定发行件。
4. 出现异常时关机取卡，移除本次加入的文件或恢复备份。插件只在运行时修改 RAM，不刷 NAND；但错误使用仍可能影响相机稳定性。

## 从源码重建

本仓库是插件级 overlay，不是完整固件发行包。先取得官方 Luminol `c954cfb02d367012d9c027362288a8a8da355fe6` 树，再把 `overlay/` 内相同相对路径的文件覆盖进去：

```bash
# 示例：最终分隔符/路径按你的 shell 调整。先用官方 c954 创建干净目录。
cp -a overlay/. /path/to/Luminol/
cd /path/to/Luminol
python tools/build_devkit.py --mod-only --no-firmware --arm-bin /path/to/xpack-arm-none-eabi/bin
```

构建会在 `out/mods/` 生成整个上游插件集合。把 `out/mods/lut17.s5p`、`lumixlab.s5p`、`hzoom.s5p`、`mp4l.s5p` 的 SHA-256 与 `manifest.json` 对照；本次交付的二进制由 xPack ARM GCC 14.2.1 构建，其他工具链可能产生不同哈希。详细步骤与 `fmtfac`/实验件的单独处理见 [`docs/BUILDING.md`](docs/BUILDING.md)。

校验交付件是否完整：

```bash
python scripts/verify_manifest.py
```

## 已知限制（务必阅读）

- **LUT17**：r4 之后本地修复了持久化与 LUT2 独立工作；但 LUT17 开启时高速电子快门连拍卡顿/稳定性限制是既有问题，r8 没有改热路径或消除该风险。
- **LUMIX Lab / Flow**：LUMIX Lab 的 BLE、Wi-Fi AP、USB-C 多栈依赖较多；Wi-Fi/BLE 需要 Luminol 的 NET 底座（本插件包不包含该固件）。当前适配未提供 BLE/Wi-Fi 的全量实机验收承诺；Flow 外接显示最终效果也需自行验证。
- **hzoom**：只针对列出的 c954+PR85 版本重建；没有对 6K/5.9K/5.4K/HDMI RAW、混合变焦全部组合给出现场保证。
- **fmtfac**：依赖自定义 Core 绕过原厂保护红线，未经 LumiMod 官方支持，存在 VFS/卡数据风险；本仓库只保留补丁与遗留源码供审计，不建议公开推荐安装。
- **hrexp**：不是稳定版。延迟初始化探针的最终功能、边界档位出片均未完成验证。
- **lvcnd**：算法/源码归 CeciliaSong；本包未改其实现。17-bit 残差缓冲约 10.5 MiB 是可选优化，受堆余量影响，失败时应回落14-bit；上游实机是 DC-S5D，本机 DC-S5 需另行确认。

## 已做的整理验证

- 把 `overlay/` 覆盖到干净的官方 c954 副本后，2026-12-30 实际重建 **GATES 1–3 PASSED，56.67s，零新增告警**；20 个产物中四个适配二进制与 `dist/` 完全一致。
- 本机没有 QEMU，且没有对所有件重新做实机功能验收；此重建不能代替相应硬件的使用验证。详细记录见 [`docs/VERIFICATION.md`](docs/VERIFICATION.md)。

## 许可与致谢

上游 Luminol 以 **MIT License** 发布（Copyright (c) 2026 LumiMod）。本整理的本地适配/修复同样按 MIT 提供，并保留上游声明；各 PR 的原始作者归属见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。请在公开发布时保留 `LICENSE`、该声明及各来源 README；不要把第三方原始贡献改写成自己的原创。

主要致谢：LumiMod/Luminol、PR #73 choedak94、PR #80 CeciliaSong、PR #84 zwx3143384922、PR #85 LIU-Y-K、PR #89 cnpg666，以及上游旧版本中 MP4 Lite 与格式工厂的作者。
