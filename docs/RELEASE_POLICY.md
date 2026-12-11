# Release Policy

## Why not publish everything?

The program contains more than the 13 repositories in this portfolio. Publishing
everything would look more impressive and be less useful: unpublished paper
drafts, internal audits, model-only performance tables and security-sensitive
prototypes would drown the reusable artifacts and expose claims that have not
survived review.

The public release is a **curated subset**, not the whole program.

## Criteria for public release

A repository is eligible only if all eight conditions hold.

1. **Single purpose.** One repository answers one question. A repository that
   contains several unrelated subprojects is split or kept private.
2. **Clean-clone gate.** A fresh `git clone` followed by `python verify.py`
   passes without private files, network access or un-exported siblings.
3. **Independently runnable check.** At least one test, simulation, lint or
   validation command runs from a clean clone and is quoted with its exit code
   in `docs/REVIEW.md`.
4. **No secrets.** No tokens, private keys, credentials, personal data or
   internal-only URLs. A secret scan is run before the visibility change.
5. **No unpublished manuscripts.** Paper drafts, reviewer material and
   submission packages stay private until publication.
6. **No unverified headline claims.** If a number is model-only, the README says
   "model-only". If a target was not built, the README says "not built".
7. **Explicit limitations.** The README has a limitations section; the review
   has a "not verified" list.
8. **MIT-compatible license.** The repository carries an MIT `LICENSE` and a
   `PROVENANCE.json` naming the source commit.

## What stays private

| Class | Why |
|---|---|
| Unpublished papers and submission packages | Authorship, anonymity, reviewer constraints |
| Internal audits and cross-repository analyses | Contain host paths, unreviewed claims and internal names |
| Model-only benchmark tables presented as measurements | Claims do not survive the evidence gate |
| Security-sensitive prototypes (e.g. an agent runtime with a known command-policy bypass) | Disclosure would be irresponsible before a fix |
| Very large corpora (paper corpus, experiment archives) | Size and licensing/third-party ambiguity |
| Incomplete OS/desktop stacks with failing self-tests | The public narrative would overstate readiness |

Private repositories are not "deleted"; they remain available to collaborators.
They can be nominated for public release once the blocking condition is fixed
and the eight criteria above are met.

## Release gates

Every public repository passes three gates before the visibility change:

1. **Integrity gate.** `python verify.py` on a fresh clone.
2. **CI gate.** The GitHub Actions workflow is green on the release commit.
3. **Review gate.** `docs/REVIEW.md` exists, contains a command ledger with exit
   codes, and separates observed / inferred / assumed claims.

The portfolio itself passes `python verify.py` (manifest and local link checks)
and CI.

## Versioning

- Each repository is tagged `v1.0.0` at the release commit.
- `v1-snapshot` tags on repositories that were renamed from earlier
  coarse-grained repositories preserve the previous head.
- `PROVENANCE.json` pins the exported bytes to a source commit. The tag names
  the release; the provenance names the source.

## Changing visibility

Public → private is allowed when a claim is found to be wrong or a security issue
is discovered. The portfolio will be updated in the same change. Private →
public requires a new review pass against the eight criteria.

## Reporting a problem

Open an issue on the affected repository with:

- the repository and tag;
- the command you ran;
- the observed output and exit code;
- the claim you believe is wrong.

Claims in [CLAIMS_AND_EVIDENCE.md](CLAIMS_AND_EVIDENCE.md) are meant to be
falsifiable; a reproducible counterexample is the most useful contribution.
