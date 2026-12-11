# Research Directions

This document defines the seven fine-grained directions in the public release,
the question each one asks, the repositories that carry it, the evidence that
exists today, and what is still open.

A direction is a **research question plus a working artifact**, not a marketing
category. Repositories are single-purpose; a direction may contain several
repositories when the question genuinely needs several artifacts (for example a
compiler and a simulator).

---

## 1. QIS-1 ISA and compiler toolchain

**Question.** Can a variable-length instruction set express wave-field,
quantum, MoE and tunnelling operations, and can it be lowered from a high-level
DSL and executed in a simulator?

**Repositories.**

| Repository | Role |
|---|---|
| [`qis-isa`](https://github.com/yuhang997613/qis-isa) | ISA specification, encoding tables, encoders/decoders, validators, backend material |
| [`qslc`](https://github.com/yuhang997613/qslc) | Production-oriented Rust compiler: QSL → HIR → MIR → LIR → QIS2, plus simulator |
| [`qsl-compiler`](https://github.com/yuhang997613/qsl-compiler) | Experimental Python compiler chains, optimizer, demo corpus and golden binaries |
| [`qis-simulator`](https://github.com/yuhang997613/qis-simulator) | Cycle-level simulator, debugger, disassembler and performance counters |

**Achievement.** The repository family covers the full path from a written ISA
to executable QIS2 containers: a 631-line specification and encoding tables
(`qis-isa`), a zero-dependency Rust compiler with 154/155 tests (`qslc`), four
Python compiler generations (`qsl-compiler`), and a debugger/profiler that runs
QIS programs (`qis-simulator`). The QIS-1 encoding is validated by 42/42
end-to-end checks and 12/12 LTO checks; the Rust compiler builds release
binaries and executes a cycle-level simulation.

**Maturity.** Research-grade, with real tests. `qslc` is the most complete
artifact. `qis-isa` is a source snapshot: the C++ backends were transcribed to
Python for validation but never compiled, because the LLVM TableGen layer is not
in the export. `qis-simulator` has a known file-level decoder defect: a six-bit
opcode field cannot encode `BARRIER`, `HLT`, or POP/EMQ/BRH instructions.

**Open problems.**

- Unify the three historical QIS2 container layouts and make the decoder
  round-trip every opcode.
- Compile the C++ LLVM/GCC backends in CI (requires the TableGen layer).
- Replace the hardcoded monorepo paths in `qsl-compiler`'s root micro-tests with
  a self-contained fixture.
- Define a versioned ISA compatibility policy.

---

## 2. Five-domain processor RTL and formal models

**Question.** What does a photonic/electronic/magnetic/quantum/acoustic
(P/E/M/Q/A) processor look like at RTL level, and which control invariants can
be stated formally?

**Repositories.**

| Repository | Role |
|---|---|
| [`pcu-rtl`](https://github.com/yuhang997613/pcu-rtl) | 5-stage PCU, five-domain FSM, CRU chip datapath, NoC, eMRAM, MoE router, testbenches |
| [`rtl-formal`](https://github.com/yuhang997613/rtl-formal) | Coq/Rocq semantics and proofs, NuSMV temporal models, executable Python reference |

**Achievement.** `pcu-rtl` contains a simulatable 5-stage QIS core (18
instructions to HALT), a 12-step five-domain FSM, and a datapath with eMRAM,
5-port 2-D mesh NoC, Wave-MoE router, barriers, schedulers and a UART bridge.
Seven curated compile groups pass; 40 of 69 testbenches elaborate cleanly.
`rtl-formal` states 455 Coq declarations, 33/33 executable reference
properties, 59/59 proof-tactic checks and three NuSMV models.

**Maturity.** `pcu-rtl`'s core is real; its integration level is incomplete.
Five `qtm_*` domain sources and `qtm_gates` were not exported, so the
five-domain PCU, CRU chip and domain fabric cannot elaborate; 27 of 69
testbenches fail for documented reasons. `rtl-formal`'s Python reference is
executable, but Coq and NuSMV are not installed in the review environment, so
the proofs and temporal models were not machine-checked in this export.

**Open problems.**

- Export the missing `qtm_*` and `qtm_gates` sources and make the chip tops
  elaborate.
- Run Coq/Rocq and NuSMV in CI (advisory job exists but was not executed
  locally).
- Resolve duplicate module names (10 duplicates across 176 Verilog files) that
  prevent whole-tree compilation.
- Reconcile the `qis_pcu_v2` "SSOT" port list with the pipeline (22 stale ports).

---

## 3. Wave-domain runtime, artifact lifecycle and rendering

**Question.** Can a complex wave-field representation serve as a common
runtime substrate for tensors, model artifacts and images?

**Repositories.**

| Repository | Role |
|---|---|
| [`wave-domain`](https://github.com/yuhang997613/wave-domain) | Complex wave tensor, operators, bridge layer, string-world, neural/quantum continuum |
| [`papercrane`](https://github.com/yuhang997613/papercrane) | Artifact lifecycle: hatch/fly/fold/pool/evolve/quantise/register/recycle |
| [`wave-renderer`](https://github.com/yuhang997613/wave-renderer) | Wave-field software renderer, CPU ray tracer, fusion tracer |

**Achievement.** `wave-domain` provides a complex tensor type with embed,
synchronize, fuse, entropy and propagate operators; 12/12 import smoke tests
pass and 377 tests pass (10 fail from two known defects). `papercrane` provides
a lifecycle state machine, scheduler, memory pool, PCU binder, registry and
meta-crane coordination, with 29/29 unit tests and 102 exported names.
`wave-renderer` turns the scalar `psi` field into images through named passes
and post-processing; a 160x90 ray-traced image was generated out of tree.

**Maturity.** This is the most exploratory direction. `papercrane` is a usable
library with two data-integrity defects (`unfold()` is lossy; `.pcr` load drops
tensors). `wave-domain`'s core is sound, but ten tests fail from an unguarded
`ThousandCraneCoordinator` and a complex-scalar `__add__` rejection.
`wave-renderer` is a demo, not a library: no unit-test framework and no image
writer.

**Open problems.**

- Fix the two `wave-domain` defects and make the full suite green.
- Make `.pcr` lossless and add a serialization test.
- Add unit tests and an image writer to `wave-renderer`.
- Decide whether the string-world and neural-continuum bridges belong in the
  same repository as the core tensor runtime.

---

## 4. CPU-executable GPU and render runtime

**Question.** Can the whole GPU stack — device, queue, shader front-end,
translation layer — be modelled deterministically in software so it can be
tested without a GPU?

**Repository.** [`render-runtime`](https://github.com/yuhang997613/render-runtime).

**Achievement.** Eight crates model the stack: `weave-rt` (device/memory/queue),
`weave-fw` (firmware), `weave-wgpu` (WGPU-shaped API), `wave-translator`
(DX12/Vulkan-shaped translation), `weave-shader` (HLSL→QSL front-end), `watt-rt`
(WATT neural-render runtime), `weave-demo` and `qcviz-rs`. Five self-contained
crates build and test offline: 58 tests pass. A graphics pipeline demo and an
SVG circuit renderer run.

**Maturity.** The model is deterministic and CI-checked, but three crates
(`weave-shader`, `watt-rt`, `weave-demo`) depend on the sibling `qslc` compiler
and are excluded; 420 of 478 in-repo tests cannot run here. Fence waits and
command submission are modelled rather than executed, and the C ABI leaks three
allocations.

**Open problems.**

- Make `qslc` a published crate or vendor the required subset so the excluded
  crates can build in a clean clone.
- Fix fence waits (one spins forever; one fabricates completion).
- Implement or explicitly document the empty submission path.
- Fix the three `Box::from_raw` leaks.

---

## 5. Platform runtime and service kernels

**Question.** Which operating-system-like services does a research runtime need,
and can they run on stock CPython with no mandatory third-party dependencies?

**Repository.** [`platform-core`](https://github.com/yuhang997613/platform-core).

**Achievement.** A single source of truth (`weave_spec.py`), a simulated
heterogeneous fabric (`weave_fabric.py`), a stack orchestrator
(`weave_stack.py`) and 20 service kernels: cache, config, event bus, plugin,
queue, workflow, stream, codec, memory, net, fs, db, security, search,
observability, scheduler, i18n, proto, compat and compiler. Twenty-six root
modules, 12,332 lines; 26/26 import; 24/26 are stdlib-only; 20/21 standalone
module demos exit 0.

**Maturity.** A strong flat-module baseline with known claim drift. Several
docstrings advertise unimplemented async event dispatch, queue persistence,
config hot-reload, plugin sandboxing, stream backpressure and workflow
timeouts. `weave_proto.py` crashes on short input, the codec binary round-trip
is asymmetric, and `weave_stack` prints 19/19 OK even when eight loaders return
`None`.

**Open problems.**

- Align docstrings with behaviour or implement the missing features.
- Fix `weave_proto` bounds checking and the codec asymmetry.
- Make `weave_stack` report partial failure.
- Split the 20 service kernels into packages with independent tests.

---

## 6. Quantum simulation and protocol stack

**Question.** Can state-vector simulation, QKD/teleportation/QEC protocols and a
communication stack share one dependency-light substrate?

**Repository.** [`quantum-stack`](https://github.com/yuhang997613/quantum-stack).

**Achievement.** `quantum_base` provides state-vector and density-matrix
simulation, entanglement, channels, QKD, teleportation, QEC and algorithms;
`quantum_comm` adds SQL, transaction, container, virtual-circuit and protocol
layers with three backends. Evidence: 475/475 base checks, 153/153 comm
assertions, 12 pytest tests, 28/28 platform-extension checks and 6/6 Qiskit
parity checks.

**Maturity.** A classical simulation of quantum protocols. QKD is
protocol-level (BB84 detection only; no authentication, privacy amplification
or abort threshold). The PCB backend needs an un-exported OS module (5 passed /
2 failed). There is no quantum hardware and no quantum advantage.

**Open problems.**

- Complete the BB84 stack (authentication, privacy amplification, abort).
- Fix the PCB backend boundary or remove it from the public test matrix.
- Add noise models and a reproducibility harness for the protocol claims.
- Separate the teaching-video package from the simulator package.

---

## 7. Bare-metal kernels and scheduler semantics

**Question.** Can the same process/scheduler/memory/IPC semantics be reproduced
across C, Rust and a hosted model?

**Repository.** [`os-kernels`](https://github.com/yuhang997613/os-kernels).

**Achievement.** A 32-bit C microkernel builds and boots in QEMU i386 (boot
banner, four processes, 1 kHz PIT, round-robin switches); a hosted Rust OS core
passes 12 tests and reproduces the Python scheduler's observable decisions; the
C fixed-point math passes 23/23 host assertions; a Linux `sched_class`
prototype and a line-protocol service exist.

**Maturity.** Research kernels. The freestanding Rust kernel links but was not
booted under QEMU (ELF64 and flat binary both rejected). The Linux module
cannot compile out of tree. Several syscalls deliberately return `ENOSYS`.

**Open problems.**

- Boot the Rust kernel under QEMU or document the exact blocker.
- Make the Linux module build against a pinned kernel tree.
- Implement the ENOSYS syscalls or remove them from the claim surface.
- Add a shared conformance suite across C, Rust and Python.

---

## How the directions fit together

The intended vertical story is:

```text
QIS-1 ISA  →  compilers  →  simulator/debugger
     │
     ├─→ PCU RTL  →  formal models
     │
     └─→ wave runtime  →  artifact lifecycle  →  renderer
                              │
GPU runtime ──────────────────┤
platform runtime ─────────────┤
quantum stack ────────────────┤
OS kernels ───────────────────┘
```

The connections are real in the code (shared ISA concepts, shared provenance
format, shared review method), but the repositories are **not** a single
buildable product. Cross-repository dependencies are documented per repository;
where a sibling is missing, the README and review say so instead of hiding it.
