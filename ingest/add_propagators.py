#!/usr/bin/env python3
"""Give every taint rule the standard container/builder taint propagators.

WHY. COVERAGE_GAP_AUDIT.md lists this as P0: 73 of 880 taint rules declare
`pattern-propagators`, and none at all in JavaScript, TypeScript, Ruby, Rust, Scala
or Swift. semgrep has no global propagator config -- each rule carries its own -- so
a rule without them loses taint the moment the value passes through a StringBuilder,
a list, a map or an array. That is not an exotic shape: it is how request data
normally reaches a sink.

Measured instance: the OWASP Benchmark trustbound category leaves 22 false negatives,
and the blocker is not sink coverage (the sinks are all present) but propagation
through `Enumeration.nextElement()`, a `HashMap.put`->`get` round trip and
`String.split(" ")[0]`.

Propagators can only ADD taint flow, so this moves recall up and precision slightly
down -- the intended direction here. The sets below are deliberately conservative:
only container writes and string builders, where "the container now holds tainted
data" is unambiguous.

    python ingest/add_propagators.py --lang java            # dry run
    python ingest/add_propagators.py --lang java --write
"""
from __future__ import annotations

import argparse
import os
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = os.path.join(REPO, "rules")

P = lambda pat, frm, to: {"pattern": pat, "from": frm, "to": to}  # noqa: E731

PROPAGATORS: dict[str, list[dict]] = {
    "java": [
        P("$SB.append($X)", "$X", "$SB"),
        P("$SB.insert($I, $X)", "$X", "$SB"),
        P("$S.concat($X)", "$X", "$S"),
        P("$M.put($K, $X)", "$X", "$M"),
        P("$M.putAll($X)", "$X", "$M"),
        P("$L.add($X)", "$X", "$L"),
        P("$L.add($I, $X)", "$X", "$L"),
        P("$L.addAll($X)", "$X", "$L"),
        P("$A[$I] = $X", "$X", "$A"),
    ],
    "csharp": [
        P("$SB.Append($X)", "$X", "$SB"),
        P("$SB.AppendFormat($F, $X)", "$X", "$SB"),
        P("$M.Add($K, $X)", "$X", "$M"),
        P("$L.Add($X)", "$X", "$L"),
        P("$L.AddRange($X)", "$X", "$L"),
        P("$A[$I] = $X", "$X", "$A"),
    ],
    "python": [
        P("$L.append($X)", "$X", "$L"),
        P("$L.extend($X)", "$X", "$L"),
        P("$L.insert($I, $X)", "$X", "$L"),
        P("$D[$K] = $X", "$X", "$D"),
        P("$D.update($X)", "$X", "$D"),
        P("$D.setdefault($K, $X)", "$X", "$D"),
    ],
    "javascript": [
        P("$A.push($X)", "$X", "$A"),
        P("$A.unshift($X)", "$X", "$A"),
        # NOT `$O[$K] = $X -> $O`: marking the container tainted inverts every
        # trust-boundary rule whose sink IS the assignment (see trusted-store-taint).
        P("Object.assign($O, $X)", "$X", "$O"),
        P("$A.concat($X)", "$X", "$A"),
        P("$S += $X", "$X", "$S"),
    ],
    "go": [
        P("append($S, $X)", "$X", "$S"),
        P("$M[$K] = $X", "$X", "$M"),
        P("$SB.WriteString($X)", "$X", "$SB"),
        P("$SB.Write($X)", "$X", "$SB"),
    ],
    "php": [
        P("$A[] = $X", "$X", "$A"),
        P("$A[$K] = $X", "$X", "$A"),
        P("$S .= $X", "$X", "$S"),
    ],
    "ruby": [
        P("$A << $X", "$X", "$A"),
        P("$A.push($X)", "$X", "$A"),
        P("$H[$K] = $X", "$X", "$H"),
    ],
}
PROPAGATORS["typescript"] = PROPAGATORS["javascript"]


def key(p: dict) -> tuple:
    return (str(p.get("pattern", "")).strip(), str(p.get("from", "")), str(p.get("to", "")))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    std = PROPAGATORS.get(args.lang)
    if not std:
        print(f"no propagator set defined for {args.lang}", file=sys.stderr)
        return 1

    changed = skipped = 0
    for dp, _d, fs in os.walk(os.path.join(RULES, args.lang)):
        for fn in sorted(fs):
            if not fn.endswith((".yml", ".yaml")):
                continue
            path = os.path.join(dp, fn)
            try:
                data = yaml.safe_load(open(path, encoding="utf-8"))
            except yaml.YAMLError:
                continue
            rules = (data or {}).get("rules") or []
            touched = False
            for r in rules:
                if not isinstance(r, dict) or r.get("mode") != "taint":
                    continue
                have = r.get("pattern-propagators") or []
                seen = {key(p) for p in have if isinstance(p, dict)}
                add = [p for p in std if key(p) not in seen]
                if not add:
                    skipped += 1
                    continue
                r["pattern-propagators"] = have + add
                touched = True
            if touched:
                changed += 1
                if args.write:
                    open(path, "w", encoding="utf-8").write(
                        yaml.safe_dump(data, sort_keys=False, width=100, allow_unicode=True))
                print(f"{'WROTE' if args.write else 'DRY  '} {os.path.relpath(path, REPO)}")
    print(f"\n{changed} rule file(s) updated, {skipped} already complete"
          f"{'' if args.write else '  (dry run)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
