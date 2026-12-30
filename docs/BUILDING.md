# 从官方 c954 复现构建

## 环境

- 本包在 Windows 上用 xPack ARM GNU Toolchain **14.2.1**、Python 3.10、Node 24 环境构建。未放入本地路径、构建缓存或用户数据。
- 需要一个干净的 [LumiMod/Luminol](https://github.com/LumiMod/Luminol) 工作树，固定为 commit `c954cfb02d367012d9c027362288a8a8da355fe6`。该基线对应 DC-S5/DC-S5D MC801 V2.90。
- 编译工具链需要 `arm-none-eabi-gcc`；本仓库不提供固件包，也不需要在正常插件构建中修改 NAND。

## 主适配层：4 个 c954 插件

在仓库根目录下，把 `overlay/` 覆盖到官方 c954 工作树：

```bash
# 假设 Luminol 为官方 c954 根目录，overlay 为本仓库的 overlay 目录
cp -a overlay/. /path/to/Luminol/
```

覆盖的文件只有：

- `plugins/lut17.c`（r8）
- `plugins/lumixlab.c`（c954 + Flow）
- `plugins/hzoom.c` 与 `plugins/hzoom_inc/s5_hzoom_logic.h`（v2.7；官方 c954 原本没有此文件）
- `plugins/mp4l.c`（旧官方低码率移植，本地未改算法）

然后按上游文档运行（示例命令，工具路径替换为你的安装位置）：

```bash
python tools/build_devkit.py --mod-only --no-firmware --arm-bin /path/to/xpack-arm/bin
```

构建器会对目录内全部插件执行 Gate 1–3。比较 `out/mods/` 与 `manifest.json` 所列四个产物；也建议运行 `tools/check_docs.py`、`tools/check_i18n.py`。重新构建本身不会自动证明相机层面的功能；本包未在交付时重新执行完整 QEMU 矩阵。

本机原有完整仓库另外包含过 PR80/hrexp 的集成改动，因此本包才单独建立干净的 c954 overlay；不要把当前这种包直接复制到已有其它本地改动的树里后忽略冲突。

## 各高级/实验件

- **LUT17 双 LUT**：只用官方 c954 头文件即可；完整源码覆盖。`patches/against-upstream-c954.patch` 可审计，不需要额外插件。
- **LUMIX Lab Flow**：使用官方 c954 的 `plugins/lumixlab_inc/` 全部头文件；本包只有被修改的 `.c`。BLE/WiFi 的完整运行还需单独获取并安装 Luminol NET 底座；本仓库不发布该固件或二进制。
- **hzoom v2.7**：同时复制 `hzoom.c` 和 `hzoom_inc/s5_hzoom_logic.h`。
- **mp4l**：仅复制 `mp4l.c`。若与官方 `v_patch` 共载，LIST 中 `v_patch.s5p` 在前。
- **legacy fmtfac**：不要放入主 overlay。需要自定义 Core 时，从干净的 c954 树对 `sdk/src/s5_hook.c` 应用 `legacy/fmtfac/core-bypass-unsafe/UNSAFE-c954-fmtfac-bypass.patch`，再把 `fmtfac.c`、`fmtfac_shell.h` 放入 `plugins/` 构建。补丁未经上游认可，可能影响文件系统安全；本包不提供已修改 Core 的可执行文件。
- **lvcnd PR80**：文件源与上游 head 一致；若放回 Luminol `plugins/`，构建器会生成 `out/mods/lvcnd.s5p`。上游测试脚本与工具注册改动这里只保留测试源文件，不自动改你的上游仓库。
- **hrexp-deferred**：WIP 探针，不应进入发行构建；本次不提供适配当前候选的 QEMU脚本，原PR测试针对旧的立即失败语义。

## 可复现性与哈希

- ARM架构固定 `-mcpu=cortex-a7 -mfpu=neon-vfpv4 -mthumb -mfloat-abi=softfp`、`-mno-unaligned-access`、栈用量与 Gate 1–3 由上游构建器控制；本仓库不改上游安全门禁。
- 不同 GCC 版本、源码换行或未固定生成步骤可能生成不同二进制，但不应改变功能验收边界。请以自己的 Gate 记录与哈希为准，不把此包哈希当作安全签名。
- `python scripts/verify_manifest.py` 核对本包文件是否被改动；如需重新生成哈希清单，先确认改动意图并提交独立 commit。
