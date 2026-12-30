# LUMIX Lab + LUMIX Flow USB-C 外接显示适配（c954）

## 来源与本地工作

- 上游基线：LumiMod/Luminol `c954cfb02d367012d9c027362288a8a8da355fe6` 的 `plugins/lumixlab.c`。
- 功能贡献：LumiMod/Luminol **PR #73**，作者 `choedak94`，提交 `fca97345630eb146fe83e23b09ea18b9eafe5ebe`（open、未合并，base 为旧版 `292e96e3…`）。
- 本地工作：把 PR #73 的三方合并到 c954，保留 c954 的日志门控/ABI，修复合并后的宏闭合；加入 Flow 独立菜单、DC-S9 USB 身份切换与 PTP 应答。PR 作者提交基础在前面，不是本项目从零设计。
- 二进制为本仓库在 c954 上重新构建，SHA 与作者旧构建不同。

## 功能范围

- 保留 LUMIX Lab 兼容层：USB-C DC-S9 `PID 0x2387`、Model 影子、USB PTP 握手、图库/照片格调/LUT 路径、BLE GATT 配对和独立 Wi-Fi AP 路由的源码。
- 新增 **LUMIX Flow** 一级菜单与 `USB外接显示器` 开关（KV `en_flow`，默认 0）；开启时同时保证 LUMIX Lab USB-C 开启，USB 模式切为 DC-S9 `PID 0x2384` / DeviceVersion 2.1，返回 Flow 所需的操作/事件/格式列表、LUT 列表、AF 区域和录制/曝光查询应答。
- 本文件也包含 LUMIX Lab 的 BLE/Wi-Fi 代码；这些无线路径需要 **Luminol NET 底座**，与本仓库的 c954 插件层是不同依赖。不包含 NET 固件镜像。

## 文件与构建

| 文件 | 说明 |
| --- | --- |
| `source/lumixlab.c` | 完整可覆盖源码，129,733 B，SHA-256 `fb458f835a2bc357dd3b518f3b00c360b6e74d297cb667d497cca21683aed807`；依赖官方 c954 `plugins/lumixlab_inc/*` |
| `dist/lumixlab.s5p` | 76,156 B，SHA-256 `03d04e1d72105bc29e198e52c3c402097729c2d4658f23e1cb4e32e69598d1b8`；payload 71,424 B、BSS 20,088 B、relocs 1,175 |
| `patches/against-upstream-c954.patch` | 官方 c954 → 本适配源码的干净统一差异（29 hunks） |

c954 上 GATES 1–3 构建通过，无新增警告；本机没有运行该插件的 QEMU。

## 实测边界与注意

- 相机实机日志可见本插件初始化成功，USB-C PTP 能完成设备能力查询、LUT/图库相关会话和配对查询；用户在排查 LUMIX Lab 时也观察到 USB 侧交互正常。
- **未找到可引用的最终实机确认：LUMIX Flow 在 iPhone/iPad/Mac 上稳定出图、录制状态/曝光显示全部正常。** 原 PR 是 open 状态，最终 Flow 功能请以自己设备的测试为准。
- BLE/Wi-Fi：插件可启动广告并接受查询，但本地只确认了“请求已入队/开始广播”的日志；未取得手机端 GATT 配对完成和 Wi-Fi/BLE 全流程最终验收。NET 底座缺失/原厂蓝牙占用/手机权限或手机缓存都可能导致连接失败，不能把源码存在等同已验证。
- 曾在排查中确认 Wi-Fi 凭据行 `SSID / 8位密码` 较长会被单行界面省略；现有 c954 Core 可按 `DISP` 查看“完整内容”。本开源整理未修改该界面，也未改动 LUMIX Lab 源码以外的隐私/串号数据。
- 许可：MIT（上游 LumiMod）；PR #73 的原始作者 `choedak94` 见 `THIRD_PARTY_NOTICES.md`。
