# Security Policy

## Scope

This portfolio contains research code. Some repositories intentionally model
hardware or operating-system behaviour; they are not hardened production
systems. The public repositories have been scanned for committed credentials and
private keys, but they have not received a full security audit.

## Reporting

Please do **not** open a public issue for a vulnerability.

Use GitHub's private vulnerability reporting / security advisory on the affected
repository. Include:

- the repository and tag;
- the affected file or command;
- a minimal reproduction;
- the impact you believe it has.

You will get an acknowledgement when the report is triaged. If the issue is in a
private repository, the same channel applies.

## Known classes of issue

Some `docs/REVIEW.md` files already document security-relevant findings, for
example command-policy gaps in an agent prototype or shell execution in a
desktop stack. Those prototypes are **not** part of the public release. If you
find a similar issue in a public repository, report it privately.

## Supported versions

Security fixes are applied to the latest `main` and the latest `v1.0.0` tag of
the affected repository. Older tags are archival snapshots and are not patched.
