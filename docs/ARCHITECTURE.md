# Architecture

`masklog` is intentionally small. There are three layers, and data flows in one
direction.

```text
files / stdin
     │
     ▼
 detectors.detect(text) ──► [Finding, Finding, ...]
     │
     ▼
 redactor.redact(text, findings) ──► safe text
     │
     ▼
 cli.py ──► human output / JSON / redacted file
```

## Modules

| Module | Responsibility |
| --- | --- |
| `detectors.py` | Regex/heuristic rules; returns non-overlapping `Finding` objects with byte offsets |
| `redactor.py` | Replaces findings using offsets; never re-scans text |
| `cli.py` | Argument parsing, file walking, output and exit codes |

## Design decisions

- **Offsets, not string replacement.** Findings carry `start`/`end`, so redaction
  preserves the rest of the file exactly and avoids accidental double-replacement.
- **Longest match wins.** When two rules overlap, the longer span is kept. This is
  why a `PRIVATE KEY` block is not also reported as an `EMAIL` inside it.
- **Conservative rules.** A false negative is preferable to corrupting a file.
  Credit cards must pass the Luhn checksum; phone numbers must use an
  international format.
- **No network.** There is no HTTP client, telemetry, or update check. The tool
  works offline by design.
- **Zero runtime dependencies.** Only the Python standard library is used, which
  keeps installation trivial and supply-chain surface small.

## Testing

Tests use the standard library `unittest` runner and run on Python 3.9, 3.11 and
3.13 in CI. Detector tests cover both positive matches and important
false-positive cases.
