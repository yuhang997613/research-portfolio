# Contributing

Thanks for looking at the portfolio. The repositories are research artifacts, not
a single product, so the most useful contributions are small, evidence-backed
fixes.

## Before you open a pull request

1. Pick one repository. Each repository has a single purpose and its own
   `docs/REVIEW.md`.
2. Run the repository gate from a clean clone:

   ```bash
   python verify.py
   ```

3. Run the tests the README advertises. If a target cannot build because a
   sibling repository is missing, say so rather than deleting the target.
4. Add or update a test for the behaviour you change. If a test cannot be added
   (for example, a hardware target), explain why in the pull request.

## What we accept

- Fixes for documented defects, with a reproducible command and observed output.
- New tests that run from a clean clone.
- Documentation corrections where the code and the README disagree.
- Portability fixes (Windows/Linux, Python 3.11/3.13, Rust stable).

## What we do not accept

- Removing limitations or "not verified" statements without new evidence.
- Publishing secrets, personal paths, private data or unpublished manuscripts.
- Claims that a model-only number is a measurement.
- Changes that make a repository depend on a private sibling without documenting
  the dependency.

## Review standard

A change is merged when:

- `python verify.py` passes;
- CI is green;
- the new behaviour has a test or a documented reason it cannot have one;
- the README and `docs/REVIEW.md` remain accurate.

## Reporting a security issue

Do not open a public issue. Use GitHub's private security advisory on the
affected repository, or contact the maintainer through the profile listed on
GitHub. See [SECURITY.md](SECURITY.md).
