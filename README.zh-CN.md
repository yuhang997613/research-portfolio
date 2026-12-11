# 开放研究组合：波场计算栈

[![CI](https://github.com/yuhang997613/research-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/yuhang997613/research-portfolio/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**中文** · [English](README.md)

这是一套 **13 个单用途仓库** 的公开开源版本，来自一个关于**波场 / 多物理域计算**的独立研究计划。仓库构成一条纵向技术栈：指令集、两套编译器、仿真器/调试器、处理器 RTL 与形式化模型、波场运行时、GPU 运行时、平台运行时、量子模拟栈和裸机内核。

这不是把整个单体仓库直接公开。每个公开仓库只回答一个问题，具备：

- 独立的 `python verify.py` 完整性门禁；
- GitHub Actions CI；
- `docs/REVIEW.md`：记录真实命令、退出码，并把 **observed / inferred / assumed** 分开；
- README 中明确的限制与“不宣称”的部分。

未发表论文、内部审计、未经验证的性能数字、含已知安全问题的原型，继续留在私有仓库。

> **这里没有什么**：没有流片、没有量产内核、没有量子硬件、没有量子优势声明。这些是研究工件：部分可复现、边界清楚，并且对“尚未做到的部分”保持诚实。

## 技术栈

```mermaid
flowchart TB
  subgraph Toolchain
    ISA[qis-isa<br/>ISA 规范 + 编解码]
    RUST[qslc<br/>Rust 编译器 + QIS2 仿真]
    PY[qsl-compiler<br/>Python 编译器链]
    SIM[qis-simulator<br/>仿真器 + 调试器]
  end
  subgraph Hardware
    RTL[pcu-rtl<br/>5 级 PCU + 五域 fabric]
    FORMAL[rtl-formal<br/>Coq/Rocq + NuSMV]
  end
  subgraph WaveRuntime
    WD[wave-domain<br/>张量模型 + 桥接]
    PC[papercrane<br/>工件生命周期]
    WR[wave-renderer<br/>软件波场渲染]
  end
  subgraph Systems
    GPU[render-runtime<br/>CPU 可执行 GPU 栈]
    PLAT[platform-core<br/>26 个运行时服务]
    OS[os-kernels<br/>C + Rust 微内核]
  end
  subgraph Quantum
    Q[quantum-stack<br/>态矢量模拟 + QKD/QEC]
  end
  ISA --> RUST
  ISA --> PY
  ISA --> SIM
  ISA --> RTL
  RTL --> FORMAL
  WD --> PC
  WD --> WR
  GPU --> WR
  PLAT --> OS
  Q --> PLAT
```

## 公开仓库

| # | 仓库 | 方向 | 内容 | 证据一览 |
|---:|---|---|---|---|
| 1 | [`qis-isa`](https://github.com/yuhang997613/qis-isa) | QIS 工具链 | QIS-1 变长 ISA、规范、编码表、编解码器、验证器 | 4/5 验证器；12/12 LTO；42/42 端到端；C++ 未编译 |
| 2 | [`qslc`](https://github.com/yuhang997613/qslc) | QIS 工具链 | 零依赖 Rust QSL 编译器 + 周期级仿真器 | 154/155 测试；1 个已记录的预期失败 |
| 3 | [`qsl-compiler`](https://github.com/yuhang997613/qsl-compiler) | QIS 工具链 | 四代 Python QSL→QIS 编译器链与示例语料 | 19/19 程序可编译；2/2 chain-2 检查 |
| 4 | [`qis-simulator`](https://github.com/yuhang997613/qis-simulator) | QIS 工具链 | 周期级仿真器、GDB 风格调试器、反汇编、性能计数器 | 16 个测试；4 个调试程序；6/6 性能断言 |
| 5 | [`pcu-rtl`](https://github.com/yuhang997613/pcu-rtl) | 五域硬件 | 5 级 PCU RTL、五域 FSM、eMRAM/NoC/MoE 数据通路 | 7/7 编译组；18 条指令仿真；40/69 testbench 可展开 |
| 6 | [`rtl-formal`](https://github.com/yuhang997613/rtl-formal) | 五域硬件 | Coq/Rocq 语义与证明、NuSMV 模型、可执行参考 | 33/33 参考性质；90/91 Python 测试；Coq 未在本机编译 |
| 7 | [`wave-domain`](https://github.com/yuhang997613/wave-domain) | 波场运行时 | 复波张量、桥接层、string-world、神经/量子连续体 | 12/12 导入；377 通过 / 10 失败 |
| 8 | [`papercrane`](https://github.com/yuhang997613/papercrane) | 波场运行时 | 工件生命周期、演化、调度、池、量化、注册表 | 29/29 测试；102 个导出名 |
| 9 | [`wave-renderer`](https://github.com/yuhang997613/wave-renderer) | 波场运行时 | 纯 Python 波场渲染器、CPU 光线追踪、融合追踪 | 两个 demo 通过；160×90 图像；无单元测试框架 |
| 10 | [`render-runtime`](https://github.com/yuhang997613/render-runtime) | GPU 运行时 | CPU 可执行的 GPU 栈：设备、队列、WGPU 风格 API、着色器前端、翻译层 | 5 个 crate 共 58 个测试；3 个依赖 qslc 的 crate 明确排除 |
| 11 | [`platform-core`](https://github.com/yuhang997613/platform-core) | 平台运行时 | 规范、fabric、栈编排器和 20 个服务内核，纯 CPython | 26/26 导入；24/26 仅标准库；20/21 demo |
| 12 | [`quantum-stack`](https://github.com/yuhang997613/quantum-stack) | 量子栈 | 态矢量模拟、通信栈、BB84/隐形传态/QEC 流程 | 475/475 base 检查；153/153 comm 断言；12 个测试 |
| 13 | [`os-kernels`](https://github.com/yuhang997613/os-kernels) | OS 内核 | C/Rust 裸机内核、托管 Rust OS 核心、Linux 调度器原型 | 12 个 Rust 测试；23/23 C host 测试；C 内核 QEMU i386 启动 |

## 七个细分方向

详细论述见 [docs/DIRECTIONS.md](docs/DIRECTIONS.md) 与
[docs/RESEARCH_NARRATIVE.zh-CN.md](docs/RESEARCH_NARRATIVE.zh-CN.md)：

1. **QIS-1 ISA 与编译器工具链**：为波场/量子混合机器设计变长指令集，并用两套独立编译器与仿真器验证。
2. **五域处理器 RTL 与形式化模型**：P/E/M/Q/A 五域 fabric 的 RTL，以及控制不变量的 Coq/NuSMV 模型。
3. **波场运行时、工件生命周期与渲染**：复波场作为张量、模型工件和图像的共同表示。
4. **CPU 可执行 GPU 与渲染运行时**：把整个 GPU 栈建模为确定性软件，无 GPU 也能测试。
5. **平台运行时与服务内核**：研究运行时所需的 OS 风格服务，纯 CPython 可跑。
6. **量子模拟与协议栈**：态矢量/密度矩阵模拟，QKD、隐形传态与 QEC 流程。
7. **裸机内核与调度语义**：在 C、Rust 和托管模型之间复现同一套调度/IPC 语义。

## 证据纪律

- `python verify.py` 检查 provenance 哈希、Python 编译、README 链接；fresh clone 必须通过。
- CI 只运行无需私有 sibling 的检查；无法运行的目标会明确写出，而不是静默跳过。
- `docs/REVIEW.md` 记录命令和退出码，并区分 **observed / inferred / assumed**。
- `PROVENANCE.json` 把导出的字节固定到源提交；review 文档是可修改的脚手架。
- 绿色门禁的含义是“归档完整且列出的检查通过”，**不是**“所有研究结论都成立”。

逐条 claim 的证据表见 [docs/CLAIMS_AND_EVIDENCE.md](docs/CLAIMS_AND_EVIDENCE.md)。

## 快速开始

```bash
git clone https://github.com/yuhang997613/qslc.git
cd qslc
python verify.py
cargo test --offline
```

```bash
git clone https://github.com/yuhang997613/quantum-stack.git
cd quantum-stack
python verify.py
python -m pytest
```

组合自身的检查：

```bash
git clone https://github.com/yuhang997613/research-portfolio.git
cd research-portfolio
python verify.py
```

## 不宣称的部分

- 没有真实流片、没有 GDS、没有 tape-out sign-off。
- 没有量产内核、没有量产 agent runtime。
- 没有量子硬件、没有量子优势。
- 不宣称每个仓库在干净 clone 中能构建所有目标；缺失 sibling 的边界在每个仓库中写明。
- 不宣称私有研究语料中的性能数字已经验证；它们不在本次公开范围内。

## 发布策略

公开标准与私有原因见 [docs/RELEASE_POLICY.md](docs/RELEASE_POLICY.md)。简言之：公开 = 可复用代码/规范 + 通过门禁 + 无密钥 + 无未发表论文 + 明确限制。

## 许可

MIT，见 [LICENSE](LICENSE)。每个仓库各自携带 MIT `LICENSE` 与 `PROVENANCE.json`；本组合不再授权代码。

## 引用

使用某个组件时，请引用该仓库及其 `v1.0.0` tag。机器可读清单见 [portfolio.json](portfolio.json)。
