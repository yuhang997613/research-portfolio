# Claims and Evidence

This is the per-claim audit trail for the public release. It exists because a
repository name is not evidence.

Registers:

- **observed** — a command was run and its output is quoted in the repository's
  `docs/REVIEW.md`;
- **inferred** — the observed output supports the claim, but a component was not
  executed;
- **assumed** — a premise supplied for the release, not verified.

A claim marked **not claimed** is deliberately outside the public release.

## Summary

| Claim | Register | Evidence | Does not establish |
|---|---|---|---|
| QIS-1 encodings are internally consistent | observed | `qis-isa`: 4/5 validators, 12/12 LTO, 42/42 e2e | C++ backends compile; hardware correctness |
| `qslc` compiles QSL and simulates QIS2 | observed | 154/155 tests; release build; CLI | Full ISA coverage; formal correctness |
| `qsl-compiler` compiles the demo corpus | observed | 19/19 `.qs` compile; 2/2 chain-2 checks | Its root micro-tests; optimizer correctness |
| `qis-simulator` debugs QIS programs | observed | 16 tests; 4 debugger programs; 6/6 perf | File decoder for all opcodes (known defect) |
| PCU RTL core simulates | observed | 7/7 compile groups; 18-instruction HALT sim | Five-domain/chip integration (missing sources) |
| Formal properties hold | observed (Python reference) / not checked (Coq) | 33/33 reference; 90/91 tests | Coq proofs; NuSMV model checking |
| Wave tensor runtime works | observed | 12/12 imports; 377 pass | Full suite (10 failures); all bridges |
| Papercrane lifecycle works | observed | 29/29 tests; 102 exports | Lossless serialization; broad coverage |
| Wave renderer renders | observed | Two demos; 160x90 image | Unit-test coverage; production quality |
| GPU stack is modelled | observed | 58 tests; 5 crates | 3 excluded crates; execution semantics |
| Platform services run | observed | 26/26 imports; 24 stdlib; 20/21 demos | Docstring claims; failure handling |
| Quantum protocols simulate | observed | 475 base checks; 153 comm assertions | Quantum hardware; quantum advantage |
| C kernel boots | observed | QEMU i386 boot log | Rust kernel boot; production kernel |

## Per-repository detail

### qis-isa

- **Observed:** `qis_isel_validate.py` 40/40, `qis_emit_validate.py` 158/158,
  `qis_ra_validate.py` 40/40, `qis_linker_validate.py` 93/93, LTO 12/12,
  QIS-to-QIS2 42/42.
- **Not observed:** the LLVM TableGen validators fail because the `.td` layer is
  absent; no C++ was compiled.
- **Claim boundary:** "the encoding tables are consistent under the Python
  transcription and the included validators"; not "the LLVM backend builds".

### qslc

- **Observed:** `cargo build --release` succeeds; `cargo test` 154 passed,
  1 documented expected failure; CLI emits help and compiles a program.
- **Inferred:** the compiler produces correct code for the tested corpus only.
- **Claim boundary:** "a working Rust compiler for the tested QSL subset".

### qsl-compiler

- **Observed:** 19 `.qs` compile with `qsl_compiler.py`; chain 2 checks 2/2;
  15/20 repository programs pass with 5 skips.
- **Not observed:** all ten root micro-tests fail in a clean clone because they
  hardcode a monorepo path; `qis2mem` fails on 12 of 21 containers.
- **Claim boundary:** "experimental compiler chains with a demo corpus", not
  "a self-contained regression suite".

### qis-simulator

- **Observed:** `pytest` 16 passed; debugger 4 programs; performance 6/6.
- **Known defect:** six-bit opcode field cannot encode `BARRIER`, `HLT`, or
  POP/EMQ/BRH when reading from a file.
- **Claim boundary:** "debugger and profiler work"; not "the file decoder is
  complete".

### pcu-rtl

- **Observed:** seven curated compile groups pass; `tb_qis` 5/5 self-checks;
  40/69 testbenches elaborate.
- **Not observed:** the five-domain PCU, CRU chip and domain fabric fail
  elaboration on five missing `qtm_*` sources and `qtm_gates`.
- **Claim boundary:** "the QIS 5-stage core is simulatable"; not "the chip
  integrates".

### rtl-formal

- **Observed:** Python reference 33/33; 90/91 tests; 455 Coq declarations
  inspected; 59/59 proof-tactic checks.
- **Not observed:** Coq and NuSMV were not installed, so the proofs and temporal
  models were not machine-checked.
- **Claim boundary:** "formal models plus an executable reference"; not
  "machine-checked proofs".

### wave-domain

- **Observed:** 12/12 imports; core tensor/operator demo; 377 passed, 10 failed.
- **Known defects:** unguarded `ThousandCraneCoordinator`; `__add__` rejects
  complex scalars.
- **Claim boundary:** "the core tensor runtime works"; not "the full suite is
  green".

### papercrane

- **Observed:** 29/29 unit tests; 102 exports; lifecycle/morph/pool smokes.
- **Known defects:** `unfold()` is lossy; `.pcr` load drops tensors.
- **Claim boundary:** "usable lifecycle core with a narrow test suite"; not
  "lossless serialization".

### wave-renderer

- **Observed:** `weave_render.py` 9.65 s; `weave_rt_render.py` 27.66 s; 160x90
  PNG generated out of tree.
- **Not observed:** no unit-test framework; five of eight root modules need
  un-exported siblings.
- **Claim boundary:** "a research renderer with runnable demos"; not "a
  production renderer".

### render-runtime

- **Observed:** 58 tests across five crates; offline metadata/check/test; two
  demos.
- **Not observed:** three crates need `qslc`; 420 of 478 tests cannot run here;
  fences/submission are modelled.
- **Claim boundary:** "a deterministic CPU model of the stack"; not "a GPU
  driver".

### platform-core

- **Observed:** 26/26 imports; 24/26 stdlib-only; 20/21 demos; fabric and stack
  demos.
- **Known defects:** `weave_proto` crash; codec asymmetry; unenforced workflow
  timeout; claim drift in docstrings.
- **Claim boundary:** "a flat-module runtime library with documented drift"; not
  "all advertised features exist".

### quantum-stack

- **Observed:** 475/475 base checks; 153/153 comm assertions; 12 pytest; 28/28
  platform-extension; 6/6 Qiskit parity.
- **Not observed:** PCB backend 5 passed / 2 failed; QKD is detection-only.
- **Claim boundary:** "classical simulation of quantum protocols"; not "quantum
  hardware" and not "quantum advantage".

### os-kernels

- **Observed:** 12 Rust tests; 23/23 C host assertions; C kernel boots in QEMU
  i386; scenario and service run.
- **Not observed:** Rust kernel QEMU boot; Linux module out-of-tree build.
- **Claim boundary:** "research kernels with a booting C microkernel"; not "a
  production OS".

## Claims deliberately not made public

The private part of the program contains unpublished manuscripts, internal
audits, benchmark suites with model-only numbers and prototypes with known
security issues. They are not included in this release and are not covered by
the table above. The release policy explains the boundary.

## How to challenge a claim

1. Clone the repository at its `v1.0.0` tag.
2. Run `python verify.py`.
3. Run the commands in `docs/REVIEW.md`; every row has an exit code.
4. If a claim in this table is wrong, open an issue with the command and the
   observed output. The table is meant to be falsifiable.
