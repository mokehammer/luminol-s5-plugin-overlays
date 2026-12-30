# 第三方组件与来源声明 / Third-Party Notices

本仓库是社区整理，不是官方发布。所有上游代码、衍生修改及实验件均保留原归属；下列作者/项目不代表为本仓库或修改后的二进制背书。

## 1. Luminol

- 项目：https://github.com/LumiMod/Luminol
- 基线提交：`c954cfb02d367012d9c027362288a8a8da355fe6`（LUMIX DC-S5 DevKit / Luminol）
- 许可：MIT License，Copyright (c) 2026 LumiMod；完整文本见根目录 `LICENSE`。
- 用于：`lut17-dual`、`lumixlab-flow` 的上游基线与官方支持头文件；共享 ABI、工具链约束和文档思路。

## 2. 上游 PR 与原始作者

| 用途/目录 | 来源 | 作者 | 状态（整理时） |
| --- | --- | --- | --- |
| `plugins/lumixlab-flow/` | [LumiMod/Luminol PR #73](https://github.com/LumiMod/Luminol/pull/73)，head `fca97345630eb146fe83e23b09ea18b9eafe5ebe`，来自 `choedak94/Luminol` | `choedak94` | open / 未合并；本地合并到 c954 并修复日志门控 |
| `plugins/lut17-dual/` | [LumiMod/Luminol PR #84](https://github.com/LumiMod/Luminol/pull/84)，head `87df297cc8d6ccb281b9ea9ef038c8122734b534`，来自 `zwx3143384922/Luminol` | `zwx3143384922` | open / 未合并；本地完成 ABI v3 适配、r1–r8 修复 |
| `plugins/hzoom-v27/` | [LumiMod/Luminol PR #85](https://github.com/LumiMod/Luminol/pull/85)，完整源码快照 `0fcb456bb9da78998bc3bd99e83b374179b60273`，来自 `LIU-Y-K/Luminol` | `LIU-Y-K` | open / 未合并；本地在 c954 重构建 |
| `experimental/lvcnd-pr80/` | [LumiMod/Luminol PR #80](https://github.com/LumiMod/Luminol/pull/80)，head `cfd0349b6cc9f16ae9bb50aa2e9ad96019062232d`，来自 `CeciliaSong/Luminol-S5D` | `CeciliaSong` | open / 未合并；**源码原样**收录，本地仅构建/集成 |
| `experimental/hrexp-deferred/` | [LumiMod/Luminol PR #89](https://github.com/LumiMod/Luminol/pull/89)，原始 head `4bbdc49defc09215bb960187b53137c1b93bddee`，来自作者 fork | `cnpg666` | open / 未合并；本地添加延后初始化探针，仍为 WIP |

各 PR 通过上游 MIT 项目贡献，原代码版权归各自作者/贡献者。这里只记录整理时观察到的状态；以后 PR 可能合并或更新，本仓库固定引用所列提交/哈希，不自动跟随上游。

## 3. 从旧 Luminol 版本保留的插件

`plugins/mp4l-v3/` 与 `legacy/fmtfac/` 的源码取自旧官方开发树 `f1a00cefe108e77dedce39d5a93bf28f0a6cbd00`，版权归 Luminol 及其对应贡献者，按 MIT 许可保留。`mp4l.c` 文件头注明其 V0.6.0 实现最初由 `shejicat/Luminol` 移植到 v3；`fmtfac` 是该开发树中的格式工厂实现。本仓库仅保留源码/重建的 c954 产物，未拥有原始算法版权，也不为遗留件提供官方兼容承诺。

## 4. 本地适配和修复

本次整理中的版本集成、LUT17 r1–r8 适配与修复、LUMIX Lab Flow 合并、c954 兼容性构建、文档与仓库结构，由本仓库整理与适配贡献者按 MIT 提供。原始上游/PR 版权不因本地修改而转移。

本声明不包含任何第三方商标授权；Panasonic、LUMIX、LUMIX Lab、LUMIX Flow 等名称属于其各自权利人。
