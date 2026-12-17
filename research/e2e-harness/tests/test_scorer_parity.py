"""Scorer parity: our per-testcase scoring must match vygl-rules/benchmark/
score_e2e.py exactly (we vendored its logic; this proves no drift). Skips if
the vygl-rules checkout isn't found."""
from __future__ import annotations

import importlib.util
import os
import sys

import pytest

import pipeline.score_e2e as ours

VYGL_RULES = os.environ.get("VYGL_RULES_PATH", os.path.expanduser("~/vygl-rules"))
GT = os.path.join(VYGL_RULES, "vendor/benchmark/expectedresults-1.2.csv")

SAMPLE = [
    {"file": "BenchmarkTest00001.java", "cwes": [22], "verdict": "true_positive"},
    {"file": "BenchmarkTest00001.java", "cwes": [89], "verdict": "false_positive"},
    {"file": "BenchmarkTest00002.java", "cwes": ["CWE-89"], "verdict": "true_positive"},
    {"file": "BenchmarkTest00003.java", "cwes": [328], "verdict": "uncertain"},
    {"file": "BenchmarkTest00003.java", "cwes": [327], "verdict": None},
]


def _load_vygl_scorer():
    p = os.path.join(VYGL_RULES, "benchmark/score_e2e.py")
    if not os.path.isfile(p):
        return None
    spec = importlib.util.spec_from_file_location("vygl_score_e2e", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["vygl_score_e2e"] = mod
    spec.loader.exec_module(mod)
    return mod


ref = _load_vygl_scorer()
requires_ref = pytest.mark.skipif(ref is None or not os.path.isfile(GT),
                                  reason="vygl-rules score_e2e / ground truth not found")


@requires_ref
def test_accept_sets_identical():
    assert ours.ACCEPT == ref.ACCEPT


@requires_ref
@pytest.mark.parametrize("only_tp", [False, True])
def test_per_testcase_confusion_identical(only_tp):
    gt = ours.load_gt(GT)
    our_det = ours.per_testcase_cwes(SAMPLE, only_tp=only_tp)
    ref_det = ref.per_testcase_cwes(SAMPLE, only_tp=only_tp)
    assert our_det == ref_det
    _, our_tot = ours.confusion(gt, our_det)
    _, ref_tot = ref.confusion(gt, ref_det)
    assert dict(our_tot) == dict(ref_tot)
