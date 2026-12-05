# FAQ

### Does masklog send my data anywhere?

No. It has no network code and makes no outbound connections. Everything runs on
your machine.

### Is it a replacement for secret scanning in CI?

No. Treat it as a fast local pre-check. Pair it with dedicated CI scanners such
as GitHub secret scanning or gitleaks.

### Why did it miss a secret?

Detection is regex/heuristic based and intentionally conservative. Open an issue
with a **fake** example and we can add or tune a rule.

### Why is a number flagged as a phone number?

`PHONE` only matches international-format numbers (a leading `+`, or parentheses).
Use `--exclude PHONE` to skip the detector.

### Can I keep the original length of a value?

Yes: `--style stars` replaces each value with `*` of the same length. Be aware
that length itself can leak information about the secret.

### Does it modify my files?

Only with `--in-place`. `scan` never writes, and `redact` writes a copy unless you
ask it to overwrite.

### Which Python versions are supported?

Python 3.9 and newer, with no third-party runtime dependencies.

### How do I report a security issue?

See [SECURITY.md](../SECURITY.md). Please do not open a public issue containing
real secrets or personal data.
