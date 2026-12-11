# Open Research Portfolio — Wave-Field Computing Stack

[![CI](https://github.com/yuhang997613/research-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/yuhang997613/research-portfolio/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**English** · [中文](README.zh-CN.md)

A curated, MIT-licensed release of **13 single-purpose repositories** from an
independent research program on wave-field and multi-domain computing. The
repositories form a vertical stack: an instruction set, two compilers, a
simulator/debugger, processor RTL and formal models, wave-domain runtimes,
a GPU runtime, a platform runtime, a quantum simulation stack and bare-metal
kernels.

The release is deliberately **not** a dump of everything. Each public
repository has a single responsibility, a `verify.py` repository gate, a CI
workflow, a review document with observed command output, and a README that
states its limitations. Unpublished papers, internal audits, unverified
performance claims and security-sensitive prototypes remain private.

> **What this is not.** There is no silicon, no production kernel, no quantum
> hardware and no claim of quantum advantage. These are research artifacts:
> useful, reproducible in parts, and honest about the parts that are not.

## The stack

```mermaid
flowchart TB
  subgraph Toolchain
    ISA[qis-isa<br/>ISA specification + encoders]
    RUST[qslc<br/>Rust compiler + QIS2 simulator]
    PY[qsl-compiler<br/>Python compiler chains]
    SIM[qis-simulator<br/>simulator + debugger]
  end
  subgraph Hardware
    RTL[pcu-rtl<br/>5-stage PCU + five-domain fabric]
    FORMAL[rtl-formal<br/>Coq/Rocq + NuSMV models]
  end
  subgraph WaveRuntime
    WD[wave-domain<br/>tensor model + bridges]
    PC[papercrane<br/>artifact lifecycle]
    WR[wave-renderer<br/>software wave renderer]
  end
  subgraph Systems
    GPU[render-runtime<br/>CPU-executable GPU stack]
    PLAT[platform-core<br/>26 runtime services]
    OS[os-kernels<br/>C + Rust microkernels]
  end
  subgraph Quantum
    Q[quantum-stack<br/>state-vector simulation + QKD/QEC]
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

## Public repositories

| # | Repository | Direction | What it is | Evidence at a glance |
|---:|---|---|---|---|
| 1 | [`qis-isa`](https://github.com/yuhang997613/qis-isa) | QIS toolchain | QIS-1 variable-length ISA, specification, encoding tables, encoders and validators | 4/5 validators; 12/12 LTO checks; 42/42 e2e checks; C++ not compiled |
| 2 | [`qslc`](https://github.com/yuhang997613/qslc) | QIS toolchain | Standalone zero-dependency Rust compiler for QSL + cycle-level simulator | 154/155 tests; one expected failing test |
| 3 | [`qsl-compiler`](https://github.com/yuhang997613/qsl-compiler) | QIS toolchain | Four-generation Python QSL-to-QIS compiler chains and demo corpus | 19/19 programs compile; 2/2 chain-2 checks |
| 4 | [`qis-simulator`](https://github.com/yuhang997613/qis-simulator) | QIS toolchain | Cycle-level QIS simulators, GDB-style debugger, disassembler, performance counters | 16 tests; 4 debugger programs; 6/6 perf assertions |
| 5 | [`pcu-rtl`](https://github.com/yuhang997613/pcu-rtl) | Five-domain hardware | 5-stage PCU RTL, five-domain FSM, eMRAM/NoC/MoE datapath | 7/7 compile groups; 18-instruction simulation; 40/69 testbenches elaborate |
| 6 | [`rtl-formal`](https://github.com/yuhang997613/rtl-formal) | Five-domain hardware | Coq/Rocq semantics and proofs, NuSMV models, executable reference | 33/33 reference properties; 90/91 Python tests; proofs not machine-checked here |
| 7 | [`wave-domain`](https://github.com/yuhang997613/wave-domain) | Wave runtime | Complex wave tensor model, bridge layer, string-world, neural/quantum continuum | 12/12 imports; 377 pass / 10 fail |
| 8 | [`papercrane`](https://github.com/yuhang997613/papercrane) | Wave runtime | Lifecycle, evolution, scheduling, pools, quantisation and registry for model artifacts | 29/29 tests; 102 exports |
| 9 | [`wave-renderer`](https://github.com/yuhang997613/wave-renderer) | Wave runtime | Pure-Python wave-field renderer, CPU ray tracer, fusion tracer | Two demos pass; 160x90 image generated; no unit-test suite |
| 10 | [`render-runtime`](https://github.com/yuhang997613/render-runtime) | GPU runtime | CPU-executable GPU stack: device, queue, WGPU-shaped API, shader front-end, translation layer | 58 tests across 5 crates; 3 qslc-dependent crates documented as excluded |
| 11 | [`platform-core`](https://github.com/yuhang997613/platform-core) | Platform runtime | Spec, fabric, stack orchestrator and 20 service kernels on stock CPython | 26/26 imports; 24/26 stdlib-only; 20/21 demos |
| 12 | [`quantum-stack`](https://github.com/yuhang997613/quantum-stack) | Quantum stack | State-vector simulator, communication stack, BB84/teleportation/QEC flows | 475/475 base checks; 153/153 comm assertions; 12 tests |
| 13 | [`os-kernels`](https://github.com/yuhang997613/os-kernels) | OS kernels | C and Rust bare-metal kernels, hosted Rust OS core, Linux scheduler prototype | 12 Rust tests; 23/23 C host tests; C kernel boots in QEMU i386 |

## Research directions

The seven directions below are described in detail in
[docs/DIRECTIONS.md](docs/DIRECTIONS.md):

1. **QIS-1 ISA and compiler toolchain** — a variable-length ISA for
   wave-field/quantum hybrid machines, two independent compilers and a
   simulator/debugger.
2. **Five-domain processor RTL and formal models** — a P/E/M/Q/A processor
   fabric at RTL level plus Coq/NuSMV models of its control invariants.
3. **Wave-domain runtime, artifact lifecycle and rendering** — a complex
   wave-field data model used for tensors, model artifacts and images.
4. **CPU-executable GPU and render runtime** — the whole GPU stack modelled in
   deterministic software so it can be tested without a GPU.
5. **Platform runtime and service kernels** — the operating-system-like
   services a research runtime needs, on stock CPython.
6. **Quantum simulation and protocol stack** — state-vector/density-matrix
   simulation with QKD, teleportation and QEC protocol flows.
7. **Bare-metal kernels and scheduler semantics** — the same scheduling and IPC
   semantics reproduced across C, Rust and a hosted model.

For the full argument, achievements and open problems, read
[docs/RESEARCH_NARRATIVE.md](docs/RESEARCH_NARRATIVE.md). For a per-claim
evidence table, read [docs/CLAIMS_AND_EVIDENCE.md](docs/CLAIMS_AND_EVIDENCE.md).

## Evidence discipline

Every public repository follows the same rules:

- `python verify.py` checks provenance hashes, Python compilation and README
  links; a fresh clone must pass it.
- CI runs the checks that are reproducible without private siblings. Some
  repositories deliberately exclude crates or tests that need an un-exported
  sibling, and say so in the README and review document.
- `docs/REVIEW.md` records commands **with exit codes** and separates
  **observed**, **inferred** and **assumed** claims.
- `PROVENANCE.json` pins the exported bytes to a source commit. The review
  documents are scaffolding, not frozen artifacts.
- A green gate means "the archive is intact and the listed checks pass". It does
  **not** mean every research claim is validated.

## Quick start

Each repository is standalone:

```bash
git clone https://github.com/yuhang997613/qslc.git
cd qslc
python verify.py          # repository gate
cargo test --offline      # crate tests
```

For a Python repository:

```bash
git clone https://github.com/yuhang997613/quantum-stack.git
cd quantum-stack
python verify.py
python -m pytest
```

The portfolio itself is checked with:

```bash
git clone https://github.com/yuhang997613/research-portfolio.git
cd research-portfolio
python verify.py
```

## What is not claimed

- No fabricated silicon, no fabricated GDS, no tape-out sign-off.
- No production kernel, no production agent runtime.
- No quantum hardware and no quantum advantage.
- No claim that every repository builds every target in a clean clone; the
  missing-sibling boundary is documented per repository.
- No claim that the performance numbers in the private research corpus are
  validated. They are not part of this release.

## Release policy

The criteria for public release, and the reasons some repositories remain
private, are in [docs/RELEASE_POLICY.md](docs/RELEASE_POLICY.md). In short:
public means reusable code/specification, a passing repository gate, no secrets,
no unpublished paper drafts and an explicit limitations section.

## License

MIT. See [LICENSE](LICENSE). Each repository carries its own MIT `LICENSE` and
its own `PROVENANCE.json`; the portfolio does not relicense the code.

## Citation

If you use a component, cite the repository and its `v1.0.0` tag. A machine-readable
release manifest is available at [portfolio.json](portfolio.json).
