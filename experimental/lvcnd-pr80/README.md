# 第三方集成参考：Live ND `lvcnd.s5p`（PR #80）

> 此目录是上游贡献者 `CeciliaSong` 的 PR 原样集成，不是本仓库原创算法。在本地尚无该插件在 DC-S5 上最终实机验收的完整记录。

## 来源与本地工作

- LumiMod/Luminol PR #80：head `cfd0349b6cc9f16ae9bb50aa2e9ad96019062232d`，base `c954cfb02d367012d9c027362288a8a8da355fe6`，作者 `CeciliaSong`；PR 为 open 未合并。
- `source/lvcnd.c` 与 `source/test_lvcnd_qemu.py` 是从该 head 读取的**未修改源码**，Git blob SHA-1 分别匹配 `39512f4e…`、`e6d5a679…`。
- 本地只做了 c954 的构建、文档/测试注册和安装；没有改算法。`test_all_plugins_qemu.py` 等上游本地工具集成改动未打包进本独立仓库，二进制由本地 c954 构建环境产出。

## 功能和依赖

- 原厂实时视图合成默认仍“取较亮”；用户选择“平均 (Live ND)”后，在下一次合成暗场帧锁存平均模式，只替换三核合成叶子计算，JPEG/RW2 共用平均 RAW。逐帧动态移位权重避免固定 Q16 长时间漂移。
- 4 个 `hook_bl`：`0x067C3D5A`/`0x067C3FC0`（暗场/模式锁存）、`0x06794982`（三核任务分发）、`0x06794B3E`（合成叶子）。本地原厂 V2.90 镜像的 7 组指纹匹配、四址不在68红线；没有发现其他插件同址。
- 17-bit 残差缓冲按需从 Core Heap 申请约 10.5 MiB，帧间隔不足/无内存时回落14-bit。不是基础平均必需，但实际是否启用取决于相机负载。

## 产物与验收边界

- `dist/lvcnd.s5p`：6,320 B，SHA-256 `186cc58a3e5572c162618ef8118111ab6d8ef584af711009db9550281f2bc20a`；payload 5,696 B、BSS 392 B、relocs 148、max_stack 192 B。
- 本地 Gates 1–3、文档/i18n检查通过；本机没有 `qemu-system-arm`，未运行作者所列9组定向QEMU或allplg。
- 上游实机证据为作者 **DC-S5D V2.90**；本地相机 DC-S5 V2.90 的安装只到加载记录/待确认阶段，不能代替成片验收。复杂高光、长时间/高帧数、>4K/高分辨率或其他插件组合需自行测试。
- 许可：上游 MIT；算法、实机证据版权归原作者，详见根目录 `THIRD_PARTY_NOTICES.md`。
