# Security policy

`masklog` is a defensive tool: it helps keep secrets and personal data out of
logs and bug reports. Please help keep the project itself safe too.

## Reporting a vulnerability

**Do not open a public issue with exploit details or real data.**

- Use GitHub's private vulnerability reporting on this repository
  (**Security → Report a vulnerability**), or
- Contact the maintainers through the organization profile.

Please include:

- a description of the issue and its impact,
- steps to reproduce (use **fake** secrets and data only),
- the version or commit you tested.

We aim to acknowledge reports within a few days and will credit you in the fix
unless you prefer to stay anonymous.

## Scope

In scope: detection bypasses, redaction bugs that could leak data, crashes on
malicious input, and packaging problems.

Out of scope: the accuracy limits of regex-based detection (documented in the
README), and issues that require publishing someone else's real data to
demonstrate.

## Responsible use

Do not use `masklog` to process or publish data you are not authorized to handle.
