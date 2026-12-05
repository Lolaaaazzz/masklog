# Contributing to masklog

Thanks for helping make logs safer to share.

## Ground rules

- Use **fake** secrets and personal data in issues, tests and pull requests.
  Never paste a real key, token or person's data.
- Keep changes focused and add a test for new detectors or behavior.
- Be respectful. Harassment and doxxing are not welcome.

## Development setup

```bash
git clone https://github.com/apt-6/masklog.git
cd masklog
python3 -m pip install -e .
python3 -m unittest discover -s tests -v
```

## Adding a detector

1. Add a `Rule(...)` to `RULES` in `src/masklog/detectors.py`.
2. Add positive and negative cases to `tests/test_detectors.py`.
3. Update the detection table in `README.md`.

Prefer patterns that are specific. A detector that fires on ordinary text is
worse than one that misses a rare edge case.

## Pull requests

- One logical change per pull request.
- Describe **what** changed and **why**.
- Make sure `python -m unittest discover -s tests -v` passes.

## Security issues

See [SECURITY.md](SECURITY.md). Please report privately, not in a public issue.
