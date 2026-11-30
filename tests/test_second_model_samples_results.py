"""docs/second_model/SAMPLES_RESULTS.md (scripts/second_model_samples_results.py): rendered from
results/second_model_samples.json alone, the frozen analysis's report, which
scripts/reproduce.py rebuilds byte for byte from the tag (CI's reproduce job). The README's and
SAMPLES_RESULTS.md's numbers are checked against the JSON in test_readme_numbers.py; here, that
SAMPLES_RESULTS.md is the rendering of the committed JSON, and that the committed verdict
follows section 4's rule, recomputed from the report's own per-problem scores. No API calls,
and nothing here needs the data."""

import copy
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

from opt_agent import second_model_samples_report, stats
from opt_agent.followup_report import bootstrap_ci, bound_pp

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "second_model_samples_results.py"
spec = importlib.util.spec_from_file_location("second_model_samples_results", SCRIPT)
results = importlib.util.module_from_spec(spec)
spec.loader.exec_module(results)


@pytest.fixture(scope="module")
def committed() -> dict:
    return json.loads(results.JSON.read_text())


def test_results_md_is_rendered_from_the_committed_json(committed):
    assert results.render(committed) == results.RESULTS_MD.read_text()


def test_s2s_verdict_follows_section_4(committed):
    """From the report's per-problem scores, in the order the follow-up's contrast reads them
    (sorted by label, which the seeded bootstrap depends on): the exact sign-flip p, the
    difference and its interval, and the rule's verdict, on a complete run. Floats to 1e-12:
    the report was computed on macOS arm64, and on Linux x86_64 a sign-flip p can differ in its
    16th digit (scripts/reproduce.py's notes)."""
    s2 = committed["s2"]
    rows = sorted(committed["scores"], key=lambda row: row["problem"])
    diffs = np.array([r["sonnet_right"] - r["haiku_right"] for r in rows], dtype=float)
    assert s2["p_value"] == pytest.approx(stats.sign_flip_exact([int(d) for d in diffs]),
                                          rel=1e-12)  # fmt: skip
    assert s2["difference"] == pytest.approx(diffs.mean() / 3, rel=1e-12)
    assert s2["difference_ci95"] == pytest.approx(bootstrap_ci(diffs / 3), rel=1e-12)
    assert s2["within_pp"] == bound_pp(s2["difference_ci95"])
    assert committed["complete"] and committed["settled"] == committed["calls"] == 242
    assert s2["verdict"] == second_model_samples_report.verdict(s2["difference"],
                                                                s2["p_value"], True)  # fmt: skip
    assert s2["sonnet_right"] == sum(r["sonnet_right"] for r in rows)
    assert s2["haiku_right"] == sum(r["haiku_right"] for r in rows)
    counts = (int((diffs > 0).sum()), int((diffs < 0).sum()), int((diffs == 0).sum()))
    assert counts == (s2["problems_sonnet_higher"], s2["problems_haiku_higher"],
                      s2["problems_tied"])  # fmt: skip


def test_the_majority_of_three_follows_the_scores(committed):
    m, rows = committed["majority"], committed["scores"]
    sonnet = np.array([r["sonnet_right"] >= 2 for r in rows])
    haiku = np.array([r["haiku_right"] >= 2 for r in rows])
    assert (m["sonnet_right"], m["haiku_right"]) == (int(sonnet.sum()), int(haiku.sum()))
    only = (int((sonnet & ~haiku).sum()), int((haiku & ~sonnet).sum()))
    assert only == (m["only_sonnet_right"], m["only_haiku_right"])
    assert m["p_value"] == pytest.approx(stats.mcnemar_exact(*only), rel=1e-12)


def test_each_verdict_reads_as_its_rule(committed):
    """The renderer states the rule for whatever verdict the analysis gave."""
    rules = {"supported": "Sonnet's mean score is higher", "inconclusive": "at least alpha",
             "not supported": "a detected difference the other way",
             "incomplete": "no verdict"}  # fmt: skip
    for verdict, words in rules.items():
        data = copy.deepcopy(committed)
        data["s2"]["verdict"] = verdict
        assert words in results.render(data)
    data = copy.deepcopy(committed)
    data["s2"]["verdict"] = "inconclusive"
    assert f"no difference larger than\n{data['s2']['within_pp']} points" in results.render(data)
    assert "no difference larger than" not in results.render(committed)  # only if inconclusive
