# 研究成果叙述（中文）

## 1. 核心命题

这套研究从一个问题出发：**如果计算的原语不是整数，而是波场，计算机会是什么样？**

这个问题很容易提出，却很难变成可验证的东西。本计划把它在七个细分方向上做成可运行、可反驳的工件：

1. 一套能命名波场、量子、MoE、隧穿操作的指令集；
2. 两套从高层 DSL 到该指令集的独立编译器；
3. 能执行编译结果的仿真器与调试器；
4. 实现五个物理域的处理器 RTL，以及对其控制逻辑的形式化模型；
5. 以同一复波场表示为基础的波场运行时、工件生命周期与渲染器；
6. 可在 CPU 上执行、可测试的 GPU 栈模型与平台运行时；
7. 让调度与量子声明可检查的量子模拟栈和裸机内核。

公开的 13 个仓库，是这套研究中**可以脱离私有数据、缺失 sibling 和未发表手稿而被阅读、构建、检查**的部分。

## 2. 方法：单用途拆分 + provenance

研究最初是一个大型单体仓库。单体适合探索，不适合验证：一个绿色测试可能依赖三层目录之上的文件，一个 README 可能描述已删除的组件，审阅者无法判断某个数字到底由哪些字节产生。

公开版本采用四条规则。

**一个仓库，一个子项目。** 每个仓库只回答一个问题。如果一个问题确实需要多个工件（编译器 + 仿真器，RTL + 形式化模型），它们放在一起；其余拆分。这就是为什么公开版本是 13 个仓库，而不是一个单体，也不是 29 个随意分类。

**冻结证据，放开文档。** `PROVENANCE.json` 用 SHA-256 把导出文件固定到源提交；`verify.py` 重新哈希、编译 Python、检查 README 链接。README、CI、review 是脚手架，可以在不改写证据的前提下改进。

**逐仓对抗式审阅。** 每个仓库的 `docs/REVIEW.md` 由实际运行命令的审阅者写成，记录退出码，并区分三个寄存器：

- **observed**：命令真的运行了，输出被引用；
- **inferred**：输出支持该结论，但某个组件没有执行；
- **assumed**：为了让审阅成立而提供的前提。

这种寄存器纪律是本计划最有复用价值的工程贡献：它把“测试通过”变成“这些测试通过、那个目标没有构建、原因如下”。

**只有 claim 经得起检验才公开。** 公开条件是：单一用途、门禁通过、无密钥、无未发表论文、有明确限制、至少一个可独立运行的检查。未经验证的性能声明、内部审计、未发表手稿和含已知安全问题的原型继续私有。策略见 [RELEASE_POLICY.md](RELEASE_POLICY.md)。

## 3. 七个方向的成果

### 3.1 完整的 QIS 工具链

`qis-isa` 定义了 QIS-1：一套 82 opcode 的变长指令集，覆盖波场、量子、MoE、隧穿四族。仓库包含 631 行规范、opcode/编码表、C++ 与 Python 编解码源码、5 个静态验证器和 LLVM/GCC/PyTorch 后端材料。4/5 验证器通过，LTO 12/12，端到端 42/42。C++ 后端被转写为 Python 做行为检查，但从未编译，因为 LLVM TableGen 层不在导出中——README 明确写出这个边界，而不是把它升级成“LLVM 后端可用”。

`qslc` 是面向生产的编译器：零依赖 Rust crate，把 QSL 经 HIR、MIR、LIR 降到 QIS2 容器，并能仿真执行。154/155 测试通过，剩下一个是已记录的预期负例。`qsl-compiler` 探索四代 Python 编译器链和 19 个程序的语料，带寄存器/CFG 优化器和 golden 二进制。`qis-simulator` 提供周期级仿真、GDB 风格调试器、反汇编和性能计数器；16 个测试通过，调试器执行 4 个程序。

这是公开版本里最完整的端到端故事，也是边界最清楚的地方：QIS2 有三种历史容器布局；仿真器的 6-bit opcode 字段在从文件读回时无法编码 `BARRIER` 或 `HLT`。

### 3.2 五域处理器：RTL 与形式化

`pcu-rtl` 实现 5 级 PCU 流水线、12 步五域 FSM，以及包含 eMRAM、5 端口 2D mesh NoC、Wave-MoE 路由器、barrier、调度器和 UART 桥的 CRU 芯片数据通路。7 个精选编译组通过，QIS 核心仿真 18 条指令到 HALT。

集成层是不完整的，仓库直接写明：五个 `qtm_*` 域模型和 `qtm_gates` 没有导出，因此五域 PCU、CRU 芯片和 domain fabric 无法展开；69 个 testbench 中 40 个可展开，27 个因已记录原因失败。这是一个有价值的负面结果：五域 RTL 不是一个单文件抽象，缺失的域模型就是 claim 的真实边界。

`rtl-formal` 用 Coq/Rocq 表达 QIS 指令、PEMQT 控制和 QSL 契约的语义与证明，另有三份 NuSMV 模型和一个无依赖的 Python 可执行参考。参考实现 33/33 性质通过，90/91 Python 测试通过。但 Coq 与 NuSMV 在审阅环境中没有安装，证明和时序模型**没有**被机器检查；仓库第一段就说明这一点，而不是把“证明”写成“已验证”。

### 3.3 波场运行时

`wave-domain` 实现复波张量及 embed、synchronize、fuse、entropy、propagate 算子，并桥接 string-world 模拟、神经/量子连续体和分支/LSU RTL testbench。12/12 导入通过，377 个测试通过，10 个失败来自两个具体缺陷（未加保护的 `ThousandCraneCoordinator`、复数标量 `__add__` 拒绝）。

`papercrane` 把波场变成工件生命周期：hatch、fly、fold、pool、evolve、quantise、register、recycle。生命周期状态机、调度器、内存池、PCU binder、注册表和 meta-crane 协调层都已实现；29/29 单测通过，导出 102 个名字。两个数据完整性级缺陷（`unfold()` 有损、`.pcr` load 丢弃张量）被记录，而不是掩盖。

`wave-renderer` 用同一个标量 `psi` 场做图像：解码、平滑、按命名 pass 着色、后处理、写入帧缓冲，另有 CPU 光线追踪和融合追踪。两个 demo 通过，并在仓库外生成 160×90 图像。它是研究渲染器，不是库：没有单元测试框架，也没有图像 writer。

### 3.4 CPU 可执行的 GPU 栈

`render-runtime` 用 Rust 建模 GPU 栈：设备与内存模型、队列与命令提交、WGPU 风格 API、HLSL→QSL 着色器前端、固件层、DX12/Vulkan 风格翻译层、WATT 神经渲染运行时。五个自包含 crate 可离线构建与测试，58 个测试通过，两个 demo 可运行。

三个 crate 依赖 sibling `qslc` 编译器，被排除在工作区之外；478 个测试中有 420 个在此 checkout 中不能运行。fence 等待和命令提交是“建模”而非“执行”。仓库对所有这些都明确说明，CI 还有一个 job 断言排除项不能悄悄改变。

### 3.5 平台运行时与量子栈

`platform-core` 提供研究运行时所需的 OS 风格服务：规范、模拟异构 fabric、栈编排器，以及 20 个服务内核（cache、config、event bus、plugin、queue、workflow、stream、codec、memory、net、fs、db、security、search、observability、scheduler、i18n、proto、compat、compiler）。26 个模块、12,332 行；26/26 可导入；24/26 只依赖标准库。审阅发现真实 claim 漂移（异步 dispatch、持久化、超时未实现）和三个缺陷，仓库已记录。

`quantum-stack` 提供态矢量/密度矩阵模拟、纠缠、信道、QKD、隐形传态、QEC 和算法，以及带 SQL、事务、容器、虚电路层的通信/存储/编排栈。证据：475/475 base 检查、153/153 comm 断言、12 个 pytest、28/28 平台扩展检查、6/6 Qiskit 一致性检查。它是量子协议的经典模拟；没有量子硬件，也没有量子优势声明。

### 3.6 裸机内核

`os-kernels` 实现 32 位 C 微内核、64 位 Rust freestanding 移植、托管 Rust OS 核心和 Linux `sched_class` 原型。C 内核构建并在 QEMU i386 启动；托管核心 12 个测试通过，并复现 Python 调度器的可观察决策；C 定点数学 23/23 host 断言通过。Rust 内核能链接但未在 QEMU 启动，Linux 模块不能 out-of-tree 构建——这些限制写在 README 里。

## 4. 跨方向的工程成果

**可移植的 provenance 门禁。** 同一套 `verify.py` 模式（哈希冻结文件、编译 Python、检查 README 链接）可用于 Python、Rust、Verilog、Coq 和文档仓库。它足够小，可以审计；也足够严格，可以抓住导出漂移。

**可重复的审阅模板。** `docs/REVIEW.md` 在每个仓库中结构一致：范围、环境、带退出码的命令账本、带严重度的发现、正面结果、未验证清单、结论。即使主题不同，仓库之间也可比较。

**宁少勿滥的发布策略。** 计划中的仓库多于 13 个。公开版本是那些能通过 clean-clone 门禁和对抗式审阅的 claim 的子集；其余在修复前保持私有。策略本身是交付物的一部分，而不是事后补的说明。

## 5. 负面结果与教训

**规范不等于工具链。** `qis-isa` 可以验证编码表、把规范编译成 HTML，但没有 LLVM TableGen 层就无法构建 C++ 后端。仓库写明这一点；叙述不把它升级为“LLVM 后端可用”。

**五域 RTL 的边界是域模型。** PCU 核心可仿真，但五域与芯片顶层因缺少五个 `qtm_*` 源和 `qtm_gates` 无法展开。缺失文件本身就是发现。

**只做哈希的门禁不是测试。** 多个仓库最初 `verify.py` 通过，但模块不可导入、测试没被收集。审阅加入了 import matrix、测试 job、lint job 和显式 known-broken 列表。绿色门禁现在含义更多，但仍然不是“所有 claim 为真”。

**Claim 漂移比代码快。** `platform-core` 的 docstring 宣传了未实现的异步 dispatch 和持久化；`qis-simulator` 的文件解码器无法编码 `HLT`。两者都是通过运行代码发现的，不是通过读代码。审阅模板正因此存在。

**有些东西暂时不该公开。** 含已知 command-policy bypass 的 agent 原型、未经验证的性能表、未发表论文，不会因为代码能编译就变成适合开源的东西。它们继续私有。

## 6. 成熟度模型

| 级别 | 含义 | 例子 |
|---|---|---|
| **L3 — 可复用** | 独立构建/测试、API 有文档、无已知数据完整性缺陷 | `qslc`、`qis-isa`（规范/验证器）、`platform-core`（大体） |
| **L2 — 研究工件** | 可构建/运行，但有明确排除项或缺陷 | `pcu-rtl`、`rtl-formal`、`render-runtime`、`quantum-stack`、`os-kernels`、`papercrane`、`qis-simulator` |
| **L1 — 探索性** | 核心可用，但测试或集成不完整 | `wave-domain`、`wave-renderer`、`qsl-compiler` |
| **L0 — 私有** | claim 未验证，或涉及安全问题 | 计划中的其余仓库 |

级别衡量的是**可复用准备度**，不是研究问题本身的价值。一个 L1 工件仍然可能是最有意思的那个。

## 7. 开放问题

1. **统一 QIS2 容器**：三种历史布局、一个解码器缺陷。
2. **闭合五域 RTL**：导出 `qtm_*` 与 `qtm_gates`，或把 claim 收窄到 QIS 核心。
3. **让波场运行时测试变绿**：两个缺陷解释了 `wave-domain` 的 10 个失败。
4. **把 `qslc` 发布为 crate**：可解锁 `render-runtime` 的 420 个测试。
5. **机器检查形式化模型**：在 CI 中运行 Coq/Rocq 与 NuSMV。
6. **校准量子栈**：加入噪声模型与可复现协议 harness；不要宣称硬件。
7. **明确 platform runtime 的定位**：是服务库、模拟 OS，还是两者？当前模块集混合了两者。

## 8. 如何复现

每个仓库独立：

```bash
git clone https://github.com/yuhang997613/<repo>.git
cd <repo>
python verify.py
```

Rust 仓库另跑 `cargo test --offline`；Verilog 仓库跑 `python scripts/lint_rtl.py`（若有）；Python 仓库在存在测试套件时跑 `python -m pytest`。精确命令和退出码在各自的 `docs/REVIEW.md`。

机器可读清单：[portfolio.json](../portfolio.json)；方向图：[DIRECTIONS.md](DIRECTIONS.md)；逐条 claim：[CLAIMS_AND_EVIDENCE.md](CLAIMS_AND_EVIDENCE.md)。

## 9. 什么会改变结论

- 如果缺失的 `qtm_*` 被导出、芯片顶层能展开，五域 RTL 会从“核心”升级为“集成”。
- 如果 Coq/NuSMV 在 CI 中运行且证明通过，`rtl-formal` 会从“可执行参考”升级为“机器检查”。
- 如果 `qslc` 发布为 crate，`render-runtime` 会从“5/8 crate”升级为“完整工作区”。
- 如果波场运行时两个缺陷修复，测试会从 377/387 变为全绿。
- 如果独立团队复现基准，性能 claim 会从“仅模型”升级为“实测”。目前没有发生。
