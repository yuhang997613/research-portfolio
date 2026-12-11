# Research Narrative

## 1. Thesis

The program starts from a simple question: **what would a computer look like if
the wave field, rather than the integer, were the primitive?**

That question is easy to ask and hard to make concrete. The work here makes it
concrete in seven directions, each with a working artifact and a set of
falsifiable claims:

1. an instruction set that can name wave-field, quantum, MoE and tunnelling
   operations;
2. two independent compilers from a high-level DSL to that instruction set;
3. a simulator and debugger that can execute the result;
4. RTL for a processor that implements five physical domains, plus formal
   models of its control;
5. a wave-domain runtime, an artifact lifecycle and a renderer built on the same
   complex-field representation;
6. CPU-executable models of a GPU stack and of a platform runtime;
7. a quantum simulation stack and bare-metal kernels that make the scheduling
   and quantum claims checkable.

The release is the part of that program that can be **read, built and checked**
without private data, un-exported siblings or unpublished manuscripts.

## 2. Method: single-purpose extraction plus provenance

The program began as a large research monorepo. A monorepo is good for
exploration and bad for verification: a green test can depend on a file three
directories up, a README can describe a component that was deleted, and a
reviewer cannot tell which bytes produced a number.

The release therefore uses four rules.

**One repository, one subproject.** Each repository answers one question. When a
subproject genuinely needs several artifacts (a compiler and a simulator, or an
RTL core and its formal model), those artifacts stay together; everything else
is split out. This is why the release has 13 repositories rather than one
monorepo or 29 arbitrary buckets.

**Freeze the evidence, free the documentation.** `PROVENANCE.json` pins each
exported file to a source commit with SHA-256. `verify.py` re-hashes the frozen
files, compiles the Python, and checks README links. Documentation, CI and the
review are scaffolding: they can be improved without rewriting the evidence.

**Adversarial review per repository.** Each repository has a `docs/REVIEW.md`
written by a reviewer who ran the commands, recorded exit codes, and separated
three registers:

- **observed** — a command was run and its output is quoted;
- **inferred** — the output supports the claim but a component was not executed;
- **assumed** — a premise supplied for the review.

This register discipline is the most reusable engineering contribution of the
program. It is what turns "the tests pass" into "these tests pass, that target
was not built, and here is why".

**Public only when the claim survives.** A repository is public only if it has a
single purpose, a passing gate, no secrets, no unpublished paper drafts, an
explicit limitations section, and at least one independently runnable check.
Unverified performance claims, internal audits, unpublished manuscripts and
security-sensitive prototypes stay private. The policy is in
[RELEASE_POLICY.md](RELEASE_POLICY.md).

## 3. What was built

### 3.1 A complete QIS toolchain

`qis-isa` specifies QIS-1, a variable-length instruction set with 82 opcodes
across wave-field, quantum, MoE and tunnelling families. The repository contains
the 631-line specification, the opcode and encoding tables, encoder/decoder
source in C++ and Python, five static validators and LLVM/GCC/PyTorch backend
material. Four of the five validators pass, the LTO audit passes 12/12, and the
QIS-to-QIS2 end-to-end check passes 42/42. The C++ backends were transcribed to
Python for behavioural checks but never compiled, because the LLVM TableGen
layer is not in the export. That boundary is stated in the README rather than
hidden.

`qslc` is the production-oriented compiler: a zero-dependency Rust crate that
lowers QSL through HIR, MIR and LIR into a QIS2 container and can simulate the
result. It passes 154 of 155 tests; the remaining test is an expected negative
case. `qsl-compiler` explores four Python compiler generations and a corpus of
19 programs, with a register/CFG optimizer and golden binaries. `qis-simulator`
provides cycle-level simulators, a GDB-style debugger, a disassembler and
performance counters; 16 tests pass and the debugger executes four programs.

The toolchain is the strongest end-to-end story in the release. It is also where
the limits are clearest: there are three historical QIS2 container layouts, and
the simulator's six-bit opcode field cannot encode `BARRIER` or `HLT` when read
back from a file.

### 3.2 A five-domain processor, at RTL and in formal models

`pcu-rtl` implements a 5-stage PCU pipeline, a 12-step five-domain FSM and a CRU
chip datapath with eMRAM, a 5-port 2-D mesh NoC, a Wave-MoE router, barriers,
schedulers and a UART host bridge. Seven curated compile groups pass and the
QIS core simulates 18 instructions to HALT.

The integration level is incomplete, and the repository says so: five `qtm_*`
domain sources and `qtm_gates` were never exported, so the five-domain PCU and
the CRU chip cannot elaborate. Forty of 69 testbenches elaborate; 27 fail for
recorded reasons. This is a useful negative result: a five-domain RTL design is
not a single-file abstraction, and the missing domain models are the real
boundary of the claim.

`rtl-formal` complements the RTL with Coq/Rocq semantics for QIS instructions,
PEMQT control and QSL contracts, three NuSMV models and a dependency-free Python
reference harness. The executable reference passes 33/33 properties and 90/91
Python tests. The Coq proofs and NuSMV models were **not** machine-checked in
the review environment because the tools were absent; the repository says this
in its first paragraph rather than calling the proofs verified.

### 3.3 A wave-domain runtime

`wave-domain` implements a complex tensor type with embed, synchronize, fuse,
entropy and propagate operators, plus bridges to a string-world simulation, a
neural/quantum continuum and branch/LSU RTL testbenches. Twelve of twelve import
smokes pass and 377 tests pass; ten fail from two concrete defects (an unguarded
`ThousandCraneCoordinator` and a complex-scalar `__add__` rejection).

`papercrane` turns the wave field into an artifact lifecycle: hatch, fly, fold,
pool, evolve, quantise, register and recycle. The lifecycle state machine,
scheduler, memory pool, PCU binder, registry and meta-crane coordination are
implemented; 29/29 unit tests pass and 102 names are exported. Two defects are
data-integrity grade: `unfold()` is lossy and `.pcr` load discards tensors. They
are documented rather than papered over.

`wave-renderer` uses the same scalar `psi` field for images: decode, smooth,
shade through named passes, post-process and write to a frame buffer, with a CPU
ray tracer and a fusion tracer. The two demos pass and a 160x90 ray-traced image
was generated out of tree. It is a research renderer, not a library: there is no
unit-test framework and no image writer.

### 3.4 A CPU-executable GPU stack

`render-runtime` models the GPU stack in Rust: device and memory model, queue
and command submission, a WGPU-shaped API, an HLSL-to-QSL shader front-end, a
firmware layer, a DX12/Vulkan-shaped translation layer and the WATT neural-render
runtime. Five self-contained crates build and test offline; 58 tests pass; two
demos run.

Three crates depend on the sibling `qslc` compiler and are excluded from the
workspace; 420 of 478 tests cannot run in this checkout. Fence waits and command
submission are modelled, not executed. The repository is explicit about all of
this, and the CI has a job that asserts the exclusion cannot silently change.

### 3.5 A platform runtime and a quantum stack

`platform-core` provides the operating-system-like services a research runtime
needs: a specification, a simulated heterogeneous fabric, a stack orchestrator
and 20 service kernels (cache, config, event bus, plugin, queue, workflow,
stream, codec, memory, net, fs, db, security, search, observability, scheduler,
i18n, proto, compat, compiler). Twenty-six modules, 12,332 lines; 26/26 import;
24/26 are stdlib-only. The review found real claim drift (unimplemented async
dispatch, persistence and timeouts) and three defects, and the repository now
documents them.

`quantum-stack` provides state-vector and density-matrix simulation,
entanglement, channels, QKD, teleportation, QEC and algorithms, plus a
communication/storage/orchestration stack with SQL, transaction, container and
virtual-circuit layers. Evidence: 475/475 base checks, 153/153 comm assertions,
12 pytest tests, 28/28 platform-extension checks and 6/6 Qiskit parity checks.
It is a classical simulation of quantum protocols; there is no quantum hardware
and no claim of quantum advantage.

### 3.6 Bare-metal kernels

`os-kernels` implements a 32-bit C microkernel, a freestanding 64-bit Rust port,
a hosted Rust OS core and a Linux `sched_class` prototype. The C kernel builds
and boots in QEMU i386; the hosted core passes 12 tests and reproduces the Python
scheduler's decisions; the C fixed-point math passes 23/23 host assertions. The
Rust kernel links but was not booted under QEMU, and the Linux module cannot
compile out of tree. Those limits are in the README.

## 4. Cross-cutting engineering results

Three results are independent of any single research direction.

**A portable provenance gate.** The same `verify.py` pattern (hash frozen files,
compile Python, check README links) works across Python, Rust, Verilog, Coq and
documentation repositories. It is small enough to audit and strict enough to
catch export drift.

**A repeatable review template.** `docs/REVIEW.md` follows the same structure in
every repository: scope, environment, command ledger with exit codes, findings
with severity, positives, non-verified list, verdict. This makes repositories
comparable even when their subject matter is not.

**A release policy that prefers honesty over volume.** The program contains more
than 13 repositories. The public release is the subset whose claims survive a
clean-clone gate and an adversarial review. The rest stay private until the
claims are fixed; the policy is part of the deliverable, not an afterthought.

## 5. Negative results and lessons

**A specification is not a toolchain.** `qis-isa` can validate its tables and
compile a specification to HTML, but the C++ backends cannot be built without
the LLVM TableGen layer. The repository states this; the narrative does not
upgrade it to "LLVM backend works".

**A five-domain RTL design is bounded by its domain models.** The PCU core
simulates, but the five-domain and chip-level tops cannot elaborate because five
`qtm_*` sources and `qtm_gates` are missing. The missing files are the finding.

**A gate that only hashes is not a test.** Several repositories initially had a
`verify.py` that passed while modules were unimportable or tests were not
collected. The reviews added import matrices, test jobs, lint jobs and explicit
known-broken lists. A green gate now means more, but still not "all claims are
true".

**Claims drift faster than code.** `platform-core` docstrings advertised async
dispatch and persistence that were not implemented; `qis-simulator`'s file
decoder could not encode `HLT`. Both were found by running the code, not by
reading it. The review template exists because of this.

**Some things should not be public yet.** A prototype with a known command-policy
bypass, unverified performance claims, or unpublished paper drafts does not
become open source just because the code compiles. Those remain private.

## 6. Maturity model

| Level | Meaning | Examples |
|---|---|---|
| **L3 — reusable** | standalone build/test, documented API, no known data-integrity defects | `qslc`, `qis-isa` (spec/validators), `platform-core` (mostly) |
| **L2 — research artifact** | builds and runs with documented exclusions/defects | `pcu-rtl`, `rtl-formal`, `render-runtime`, `quantum-stack`, `os-kernels`, `papercrane`, `qis-simulator` |
| **L1 — exploratory** | core works, but tests or integration are incomplete | `wave-domain`, `wave-renderer`, `qsl-compiler` |
| **L0 — private** | claims not yet validated, or security-sensitive | the rest of the program |

The level is about **readiness for reuse**, not about the interest of the
research question. An L1 artifact can still be the most interesting one.

## 7. Open problems

1. **Unify the QIS2 container.** Three historical layouts, one decoder defect.
2. **Close the five-domain RTL.** Export `qtm_*` and `qtm_gates`, or narrow the
   claim to the QIS core.
3. **Make the wave runtime's tests green.** Two defects account for ten failures
   in `wave-domain`.
4. **Publish `qslc` as a crate.** It would unblock 420 tests in `render-runtime`.
5. **Machine-check the formal models.** Run Coq/Rocq and NuSMV in CI.
6. **Calibrate the quantum stack.** Add noise models and a reproducible protocol
   harness; do not claim hardware.
7. **Decide what the platform runtime is.** A library of services, a simulated
   OS, or both? The current module set mixes the two.

## 8. How to reproduce

Each repository is independent:

```bash
git clone https://github.com/yuhang997613/<repo>.git
cd <repo>
python verify.py
```

Rust repositories additionally run `cargo test --offline`; Verilog repositories
run `python scripts/lint_rtl.py` (where present); Python repositories run
`python -m pytest` where a test suite exists. The exact commands and exit codes
are in each `docs/REVIEW.md`.

The portfolio manifest is [portfolio.json](../portfolio.json); the direction map
is [DIRECTIONS.md](DIRECTIONS.md); the per-claim evidence is
[CLAIMS_AND_EVIDENCE.md](CLAIMS_AND_EVIDENCE.md).

## 9. What would change the conclusions

- If the missing `qtm_*` sources were exported and the chip tops elaborated, the
  five-domain RTL claim would move from "core only" to "integration".
- If Coq/NuSMV ran in CI and the proofs checked, `rtl-formal` would move from
  "executable reference" to "machine-checked".
- If `qslc` were published as a crate, `render-runtime` would move from
  "5 of 8 crates" to "full workspace".
- If the wave-domain defects were fixed, its suite would move from 377/387 to
  green.
- If an independent group reproduced the benchmarks, the performance claims
  would move from "model-only" to "measured". That has not happened.
