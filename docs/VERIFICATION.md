# 验证记录（2026-12-30）

## 主适配层重建核验

从独立、未修改的官方 Luminol `c954cfb02d367012d9c027362288a8a8da355fe6` 副本出发，仅覆盖本仓库 `overlay/` 后，在与打包产物相同的工具链（xPack ARM GCC 14.2.1）环境运行：

```text
python tools/build_devkit.py --mod-only --no-firmware --arm-bin <ARM_BIN>
```

结果：**GATES 1–3 PASSED，56.67s，零新的 [WARN]/[FAIL]**；构建出 20 个官方及适配插件，未含 `fmtfac`、`hrexp`、`lvcnd`（它们不在主 overlay）。主机测试、i18n、文档/内存检查均通过；Gate 4/5 在该 `--no-firmware` 命令下跳过。脱敏完整日志见 [`evidence/build-overlay-gates.log`](../evidence/build-overlay-gates.log)。

四个产物的 SHA-256 与本仓库 `dist/` **逐字节一致**：

| 插件 | 大小 | SHA-256 | payload / BSS / relocs / max_stack |
| --- | ---: | --- | --- |
| `lumixlab.s5p` | 76,156 B | `03d04e1d72105bc29e198e52c3c402097729c2d4658f23e1cb4e32e69598d1b8` | 71,424 / 20,088 / 1,175 / 496 B |
| `lut17.s5p` | 70,660 B | `b32a68de86c4e81dee3180e09a342310f316013ce3258bffd25e15451fde5def` | 66,752 / 20,160 / 969 / 384 B |
| `hzoom.s5p` | 11,624 B | `d0e56a0a690733618e5347f14f54b511791f3268ff511db25e88212133ce13df` | 9,900 / 132 / 423 / 128 B |
| `mp4l.s5p` | 7,588 B | `351277a82dcde2112d87c604eda31a482453c4bca8d51ddfc25b37fcc2967e` | 6,784 / 12,232 / 193 / 56 B |

所有都以 NEON-VFPv4 softfp 构建，通过 Zero-ARM-BLX/重定位审计。该重建的 Core 为未改动的官方 c954 构建（SHA-256 `b7c7b0e0c3d10a1779e380b0967e7a984d20811ecd2a97fe8049d2bef0cbdcda`），不是带 fmtfac 豁免的私人自定义 Core。

## 未在主 overlay 中的件

- `fmtfac`：需要非官方 Core 补丁，不能由未改的官方 c954 直接使用；本包保留源码、遗留二进制（之前本地构建记录）与差异补丁，不做公开推荐验收承诺。
- `hrexp-deferred`：WIP 探针，不在主 overlay，也未在本次重建中编译；不应作为稳定件。
- `lvcnd-pr80`：来自上游 PR 的原样源码；本次重建未覆盖它。先前 c954 本地构建的 `dist` 哈希记录在 manifest 中，不能把主 overlay 的 Gate 结果当作它在此环境重新验证。

## 未做/未声称

- 本机没有 `qemu-system-arm`：没有运行定向 QEMU 或 allplg 共载。上游作者的 QEMU/实机自测不等于本仓库执行记录。
- 没有重新对所有功能做本机相机验收。`hardware-confirmed` 只指 LUT17 r8 的用户既有实机确认；其余按 README 的验证边界。
- 重建成功只证明源码可编译并通过上游静态/主机门禁，不替代安全审查、硬件验证或对修改的相机文件的独立测试。
