"""Turn findings into redacted text."""

from __future__ import annotations

from typing import Iterable, List

from .detectors import Finding


def redact(text: str, findings: Iterable[Finding], style: str = "placeholder") -> str:
    """Replace every finding in *text*.

    ``style="placeholder"`` writes ``[REDACTED:LABEL]``.
    ``style="stars"`` writes a run of ``*`` with the same length as the value.
    """

    if style not in ("placeholder", "stars"):
        raise ValueError(f"unknown redaction style: {style!r}")

    ordered: List[Finding] = sorted(findings, key=lambda finding: finding.start)
    pieces: List[str] = []
    cursor = 0
    for finding in ordered:
        pieces.append(text[cursor : finding.start])
        if style == "stars":
            pieces.append("*" * max(3, finding.end - finding.start))
        else:
            pieces.append(f"[REDACTED:{finding.label}]")
        cursor = finding.end
    pieces.append(text[cursor:])
    return "".join(pieces)
