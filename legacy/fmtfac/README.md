# 遗留高风险件：fmtfac（格式工厂）与自定义 Core 依赖

> **不要把这个目录当成普通 c954 插件直接安装。** 这里的二进制只有在已经修改 Luminol Core 的 `hook_bl` 防火墙、放行格式工厂使用的三个 VFS 调用点后才能加载。官方 c954 Core 会拒绝这些钩子；本仓库不发布自定义 Core 二进制，只保留补丁供审计或在明确知情的环境自行重建。

## 来源与本地工作

- `fmtfac.c` 与 `fmtfac_shell.h` 来自旧版官方开发树 `f1a00ce`（`plugins/fmtfac.c` SHA-256 `651779fb2dec2867ca7b0da8a49ecdd21e29cae7e6364452fec6d247085690d6`；`fmtfac_shell.h` `4462107de9f11ee3d8ec427b86373d02d4294f07451634d37f0f640d13ea5099`）。
- 本地的适配是：将项目保留在 c954 运行层时，恢复其原版钩子实现并重新构建；当时更早的轮询重构未达到完整功能，未保留为最终件。源码算法不是本次从零编写。
- 旧文件头写“100% outside 49 redlines”已过时：新版 c954 红线扩展到 68 条，把其三个 VFS 调用点包括在内。未经修改的官方 c954 会报 `S5_HOOK_ERR_PROTECTED`。

## 三个需要豁免的地址

- `0x063E3CA8`：FS open 调用点 1
- `0x063E3CD8`：FS open 调用点 2
- `0x063E3DCA`：FS close 调用点

精确差异见 `core-bypass-unsafe/UNSAFE-c954-fmtfac-bypass.patch`：只对上述三址在 `sdk/src/s5_hook.c::hook_bl_unlocked` 放行，其他保护区与 inline hook 保持拒绝。上游不允许也不背书此改动。

## 产物与风险

- `source/fmtfac.c`、`source/fmtfac_shell.h`：旧版完整实现，支持 HLG Photo→HIF/HEIC、RW2 容器转换及 Live/Motion Photo 等旧功能。
- `dist/fmtfac.s5p`：58,164 B，SHA-256 `7ff4b0527104350fc26a835842ae00cf7b6d2a2944f2571abbdb5e31afc6b882`；payload 54,400 B、BSS 201,824 B、relocs 933。BSS 较大且有既有构建警告。
- 本件曾在用户明确授权的自定义 Core 配置中运行，用户早前确认“已恢复，完整可用”；但这是前一轮自定义 Core 的实际经验，不是对本仓库公开推荐使用的安全背书。
- **风险**：修改 VFS 挂载/文件访问路径的钩子可能造成文件系统访问异常、卡数据损坏、录制失败或相机不稳定；需要完整备份并自行承担风险。普通 c954 用户请不要启用。
- 许可：上游 MIT；详细归属见根目录声明。
