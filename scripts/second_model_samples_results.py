"""docs/second_model/SAMPLES_RESULTS.md: the second-model samples study's write-up, rendered
from results/second_model_samples.json alone.

- **The numbers are the frozen analysis's.** results/second_model_samples.json is what
  `python -m opt_agent.second_model_samples_report` wrote from the owner's run (the analysis
  whose hash docs/second_model/SAMPLES_FREEZE.json records), and scripts/reproduce.py rebuilds
  it byte for byte in second-model-samples-freeze's own tree. Nothing here computes a reported
  number: it only rounds and lays out the file's values.
- **The order is the second-model study's** (docs/second_model/RESULTS.md, the owner's order of
  2026-11-22): the pre-registered result first, then its effect, the secondary results, the
  descriptive ones, cost, the deviations and the limitations. The deviation's details and the
  run's notes are in docs/second_model/SAMPLES_DEVIATIONS.md, written by hand from the run's
  records.

A difference here is in percentage points: the JSON stores it as a share (Sonnet's minus
Haiku's), so it's shown times 100. The formatting helpers are scripts/second_model_results.py's,
so both write-ups show numbers alike. No API calls, no timestamps: the same JSON gives the same
bytes.

Run:  python scripts/second_model_samples_results.py   # SAMPLES_RESULTS.md from the JSON
"""

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JSON = ROOT / "results" / "second_model_samples.json"
RESULTS_MD = ROOT / "docs" / "second_model" / "SAMPLES_RESULTS.md"

FORMATS = ROOT / "scripts" / "second_model_results.py"  # the helpers both write-ups share
_spec = importlib.util.spec_from_file_location("second_model_results", FORMATS)
shown = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(shown)  # type: ignore[union-attr]
pct, p, points, usd = shown.pct, shown.p, shown.points, shown.usd


def share_interval(low_high: list[float]) -> str:
    low, high = low_high
    return f"{100 * low:.1f}–{100 * high:.1f}%"


def verdict_rule(s2: dict) -> str:
    """Section 4's rule, in words, for the verdict the analysis gave."""
    if s2["verdict"] == "incomplete":
        return "the run didn't settle every call, so there is no verdict"
    if s2["verdict"] == "inconclusive":
        return f"p is at least alpha {s2['alpha']}"
    if s2["verdict"] == "supported":
        return f"p is below alpha {s2['alpha']}, and Sonnet's mean score is higher"
    return (f"p is below alpha {s2['alpha']}, and Haiku's mean score is higher: a detected "
            "difference the other way")  # fmt: skip


def effect(s2: dict) -> list[str]:
    lines = [
        "## S2's effect (reported whatever p is)",
        "",
        "| model, samples 0 to 2 | right answers | mean score (95% bootstrap interval) |",
        "|---|---:|---|",
        f"| Claude Sonnet 5.5 | {s2['sonnet_right']} of {s2['answers_each']} "
        f"| {pct(s2['sonnet_mean_score'])} ({share_interval(s2['sonnet_mean_score_ci95'])}) |",
        f"| Claude Haiku 5.5 | {s2['haiku_right']} of {s2['answers_each']} "
        f"| {pct(s2['haiku_mean_score'])} ({share_interval(s2['haiku_mean_score_ci95'])}) |",
        "",
        "A model's mean score is its right answers over its three samples' answers. The paired",
        f"difference, **Sonnet minus Haiku: {points(s2['difference'])} points** (95% bootstrap "
        "interval",
        f"{points(s2['difference_ci95'][0])} to {points(s2['difference_ci95'][1])}), the "
        "follow-up's paired percentile bootstrap over problems.",
    ]  # fmt: skip
    if s2["verdict"] == "inconclusive":
        lines += [
            "The pre-registered reading of an inconclusive result is \"no difference larger than",
            f"{s2['within_pp']} points\" (the smallest whole number of points the interval fits "
            "inside), never \"no difference\".",
        ]  # fmt: skip
    return [*lines, ""]


def majority(m: dict) -> list[str]:
    return [
        "## Secondary: majority of three (no verdict)",
        "",
        "A problem is right for a model if two or three of its three samples are (the",
        "follow-up's secondary). Exact McNemar, two-sided, on the problems only one model's",
        "majority got right:",
        "",
        "| model | majority right | accuracy (95% Wilson) |",
        "|---|---|---|",
        f"| Claude Sonnet 5.5 | {shown.accuracy(m['sonnet_accuracy'])} |",
        f"| Claude Haiku 5.5 | {shown.accuracy(m['haiku_accuracy'])} |",
        "",
        f"Only Sonnet's majority was right on {m['only_sonnet_right']} problems, and only "
        f"Haiku's on {m['only_haiku_right']}: p = {p(m['p_value'])}.",
        f"The difference, Sonnet minus Haiku: {points(m['difference'])} points (95% bootstrap "
        "interval",
        f"{points(m['difference_ci95'][0])} to {points(m['difference_ci95'][1])}).",
        "",
    ]  # fmt: skip


def failures(f: dict) -> list[str]:
    sonnet, haiku = f["sonnet"], f["haiku"]
    return [
        "## Secondary: how the wrong answers went wrong (no test)",
        "",
        "Over each model's three samples. A *silent* failure is a verified answer (CBC and HiGHS",
        "agree on a confirmed optimum and every check passes) that's wrong; a *loud* one is no",
        "answer at all. Each sample is counted as the second-model study counted one, then added",
        "up.",
        "",
        "| | Claude Sonnet 5.5 | Claude Haiku 5.5 |",
        "|---|---|---|",
        f"| answers | {sonnet['answers']} | {haiku['answers']} |",
        f"| verified answers | {sonnet['verified']} | {haiku['verified']} |",
        f"| silent failures, of the answers | {shown.silent(sonnet['silent'])} "
        f"| {shown.silent(haiku['silent'])} |",
        "| silent failures, of the verified answers "
        f"| {shown.silent(sonnet['silent_of_verified'], of=True)} "
        f"| {shown.silent(haiku['silent_of_verified'], of=True)} |",
        "| silent failures, sample by sample "
        f"| {', '.join(map(str, sonnet['silent_by_sample']))} "
        f"| {', '.join(map(str, haiku['silent_by_sample']))} |",
        "| wrong confirmed verdicts (infeasible or unbounded) "
        f"| {sonnet['wrong_verdicts']} | {haiku['wrong_verdicts']} |",
        f"| loud failures | {sonnet['loud']} | {haiku['loud']} |",
        f"| of them, cut off at `max_tokens` | {sonnet['cut_off']} | {haiku['cut_off']} |",
        f"| errored or missing | {sonnet['errored_or_missing']} | {haiku['errored_or_missing']} |",
        "",
        "Most of each model's wrong answers are silent: every check passed, and nothing warned.",
        "",
    ]  # fmt: skip


def per_sample(data: dict) -> list[str]:
    right = data["right_by_sample"]
    return [
        "## Descriptive: right answers in each sample",
        "",
        "| right, of the problems | sample 0 | sample 1 | sample 2 |",
        "|---|---:|---:|---:|",
        "| Claude Sonnet 5.5 | " + " | ".join(map(str, right["sonnet"])) + " |",
        "| Claude Haiku 5.5 | " + " | ".join(map(str, right["haiku"])) + " |",
        "",
        "Sonnet's sample 0 (the second-model study's) and all three of Haiku's were known before",
        "this study and disclosed in its pre-registration; only Sonnet's samples 1 and 2 are",
        "new.",
        "",
    ]  # fmt: skip


def cost(data: dict) -> list[str]:
    columns = [(f"Sonnet sample {name.rsplit('_', 1)[1]}", row)
               for name, row in data["spend"].items()]  # fmt: skip
    rows = [
        ("answers", lambda r: f"{r['answers']}"),
        ("right", lambda r: f"{r['right']}"),
        ("total cost", lambda r: usd(r["cost_usd"])),
        ("cost per answer", lambda r: usd(r["cost_per_answer_usd"])),
        ("cost per right answer", lambda r: usd(r["cost_per_right_answer_usd"])),
        ("median latency", lambda r: f"{r['median_latency_s']:.1f} s"),
        ("latency per right answer", lambda r: f"{r['latency_per_right_answer_s']:.1f} s"),
        ("input tokens", lambda r: f"{r['input_tokens']}"),
        ("output tokens (thinking included)", lambda r: f"{r['output_tokens']}"),
    ]  # fmt: skip
    return [
        "## Cost and latency of the new samples (descriptive only)",
        "",
        "At Sonnet's prices (`pricing.PRICES`), from each call's token counts. Latency is API",
        "plus solver time without retry waits; it depends on load.",
        "",
        "| | " + " | ".join(name for name, _ in columns) + " |",
        "|---|" + "---:|" * len(columns),
        *[f"| {label} | " + " | ".join(show(r) for _, r in columns) + " |"
          for label, show in rows],
        "",
    ]  # fmt: skip


def render(data: dict) -> str:
    s2 = data["s2"]
    return "\n".join([
        "# The second-model samples study: results",
        "",
        "Generated by `scripts/second_model_samples_results.py` from",
        "`results/second_model_samples.json`, the frozen analysis's report",
        "(`src/opt_agent/second_model_samples_report.py`, by its hash in",
        "`docs/second_model/SAMPLES_FREEZE.json`), which `scripts/reproduce.py` rebuilds byte for",
        "byte from the tag; don't edit by hand. Every number here is in that file, and a test",
        "checks it. The study: [the pre-registration](SAMPLES_PREREGISTRATION.md); the run:",
        "`runs/second-model-samples`, the owner's, on 2026-11-23.",
        "",
        f"## Primary outcome: S2 is {s2['verdict']}",
        "",
        "S2: Claude Sonnet 5.5's single-shot answers are right more often than those of",
        "Claude Haiku 5.5, with three samples per problem from each model on the follow-up's",
        f"{data['problems']} unexposed harder problems, every setting but the model as in "
        "Haiku's run. Sonnet's",
        f"samples were right on {s2['sonnet_right']} of its {s2['answers_each']} answers and "
        f"Haiku's on {s2['haiku_right']}. Per problem (how many",
        f"of its three samples are right), Sonnet scored higher on {s2['problems_sonnet_higher']},"
        f" Haiku on {s2['problems_haiku_higher']}, and {s2['problems_tied']} tied. The",
        "follow-up's paired sign-flip test on those per-problem differences, two-sided and exact:",
        f"**p = {p(s2['p_value'])}, so S2 is {s2['verdict']}**",
        f"({verdict_rule(s2)}).",
        "The rule was fixed before the run, and there's one comparison, so no Holm correction.",
        "",
        *effect(s2),
        *majority(data["majority"]),
        *failures(data["failures"]),
        *per_sample(data),
        *cost(data),
        "## Deviations",
        "",
        "One, recorded in [`SAMPLES_DEVIATIONS.md`](SAMPLES_DEVIATIONS.md) with notes on the run,",
        "and it changes no number in the report: section 3 says output tokens are reported for",
        "each model, and the frozen analysis reports them for Sonnet's new samples only, as the",
        "same sentence's note scopes it; the other samples' counts are given there, from the",
        "run records.",
        "",
        "## Limitations",
        "",
        "- **One pipeline, tuned with Haiku.** The formulation prompt and its schema were written",
        "  and tuned on development problems with Haiku's replies only; nothing was tuned for",
        "  Sonnet. This compares the two models on this pipeline as built, not each at its best.",
        "- **The same effort label isn't the same thinking.** Both got medium effort with",
        "  adaptive thinking; Sonnet wrote fewer output tokens. At high effort either model might",
        "  do differently; that wasn't tested.",
        "- **Haiku's side was known in advance,** and so was Sonnet's sample 0: the",
        "  pre-registration disclosed both, and the verdict rule was fixed before any new reply.",
        "- **The keys are the follow-up's,** unchanged, including those an LLM judge flagged (not",
        "  verified by a person). A wrong key scores both models against the same wrong number.",
        "- **Public benchmarks.** Either model may have seen these problems in training.",
        "- **When.** Haiku's answers are from 2026-11-13 to 2026-11-14, Sonnet's sample 0 from",
        "  2026-11-22 and its samples 1 and 2 from 2026-11-23; a model served under the same id",
        "  can change between runs, and latency depends on load.",
        "",
        "## The run",
        "",
        f"`runs/second-model-samples`: {data['settled']} of {data['calls']} calls settled, with",
        f"{data['errored']} errored, so the run is complete. What it paid and how it went:",
        "[`SAMPLES_DEVIATIONS.md`](SAMPLES_DEVIATIONS.md), the notes on the run.",
        "",
    ])  # fmt: skip


def main() -> None:
    RESULTS_MD.write_text(render(json.loads(JSON.read_text())))
    print(f"wrote {RESULTS_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
