"""Patch correspondence: where does a vulnerable-side line range land in the fixed file?

The historical scorer asked "does any same-CWE (or same-rule) finding appear
anywhere in the fixed file?". A warning about an unrelated query forty lines
away then cancelled a genuine detection. Correspondence narrows the negative
sample to the *image* of the annotated defect site in the fixed file.

Definition (auditable, deterministic):

* Both files are split into lines and compared with ``difflib.SequenceMatcher``
  (``autojunk=False``) on whitespace-normalised lines; the opcodes are the
  alignment. No heuristics beyond that alignment.
* The image of vulnerable lines ``[a, b]`` is the union, over every opcode whose
  vulnerable-side range intersects ``[a, b]``, of that opcode's fixed-side range.
  ``equal`` blocks map line-for-line; ``replace`` maps to the whole replacement;
  ``delete`` maps to the empty range at its insertion point. An ``insert``
  immediately *before* the site is included, because fixes usually add a guard
  right before the sink; code inserted after the site is only reached through
  the scorer's line window.
* ``kind`` records what happened to the site: ``unchanged`` (only equal blocks),
  ``modified`` (some replace/insert), or ``deleted`` (only delete opcodes).

Every scoring record stores the opcodes that touched the site, so a reviewer can
check the mapping without rerunning anything.
"""
from __future__ import annotations

import difflib
from dataclasses import dataclass


def _norm(line: str) -> str:
    return " ".join(line.split())


@dataclass
class Image:
    start: int          # 1-based inclusive; for an empty image, start == end + 1
    end: int
    kind: str           # unchanged | modified | deleted
    opcodes: list       # [(tag, i1, i2, j1, j2)] 1-based inclusive ranges, for audit

    @property
    def size(self) -> int:
        return max(0, self.end - self.start + 1)

    def as_dict(self) -> dict:
        return {"start": self.start, "end": self.end, "kind": self.kind, "size": self.size,
                "opcodes": self.opcodes}


class PatchMap:
    def __init__(self, vuln_text: str, fix_text: str):
        self.a = vuln_text.splitlines()
        self.b = fix_text.splitlines()
        sm = difflib.SequenceMatcher(None, [_norm(x) for x in self.a],
                                     [_norm(x) for x in self.b], autojunk=False)
        self.ops = sm.get_opcodes()
        matched = sum(i2 - i1 for tag, i1, i2, _j1, _j2 in self.ops if tag == "equal")
        total = max(len(self.a), len(self.b), 1)
        # share of lines the alignment kept; 1.0 for identical files
        self.similarity = matched / total

    def image(self, start: int, end: int) -> Image:
        """Image of vulnerable lines [start, end] (1-based inclusive)."""
        s0, e0 = start - 1, end            # to 0-based half-open [s0, e0)
        lo, hi = None, None
        kinds = set()
        touched = []
        for idx, (tag, i1, i2, j1, j2) in enumerate(self.ops):
            hit = (i1 < e0 and s0 < i2) if i2 > i1 else False
            adjacent_insert = tag == "insert" and i1 == s0
            if not (hit or adjacent_insert):
                continue
            touched.append((tag, i1 + 1, i2, j1 + 1, j2))
            if tag == "equal":
                # clip to the site, map line-for-line
                cs, ce = max(i1, s0), min(i2, e0)
                js, je = j1 + (cs - i1), j1 + (ce - i1)
                kinds.add("unchanged")
            else:
                js, je = j1, j2
                kinds.add("deleted" if tag == "delete" else "modified")
            lo = js if lo is None else min(lo, js)
            hi = je if hi is None else max(hi, je)
        if lo is None:  # site beyond EOF of the vulnerable file: map to the end
            lo = hi = len(self.b)
        if kinds <= {"unchanged"}:
            kind = "unchanged"
        elif kinds <= {"deleted"}:
            kind = "deleted"
        else:
            kind = "modified"
        # back to 1-based inclusive; an empty [lo, lo) becomes start = lo+1, end = lo
        return Image(start=lo + 1, end=hi, kind=kind, opcodes=touched)
