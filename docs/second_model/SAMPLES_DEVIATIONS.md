# The second-model samples study: deviations from the pre-registration

Section 7 of [`SAMPLES_PREREGISTRATION.md`](SAMPLES_PREREGISTRATION.md): anything that runs
differently from what's written there is recorded here, with what was planned, what happened
and what it changes. The results: [`SAMPLES_RESULTS.md`](SAMPLES_RESULTS.md), from
`results/second_model_samples.json`. Claude (an LLM) checked the run and the report against
the pre-registration on 2026-11-29, after the owner's run; this is everything it found that
differs, and it changes no number in the report.

## 1. Output tokens aren't reported for every sample (2026-11-29, found checking the report)

**Planned.** Section 3's declared difference 3: "Output tokens and cut-off replies are reported
for each model (section 4's failures count cut-off replies; the cost section, the new samples'
tokens)."

**What happened.** The frozen analysis reports cut-off replies for both models (its
`failures`), but output tokens only for Sonnet's two new samples (its `spend`), as the
sentence's parenthesis scopes it: not for Haiku's three samples, or for Sonnet's sample 0. Read
alone, "for each model" promises more than that.

**What's done instead.** The counts the report leaves out are given here, from the run records,
with the frozen analysis untouched: for each sample, the latest single-shot item per problem,
over the 121 problems (Haiku's from `runs/followup-test/results.jsonl`, Sonnet's sample 0 from
`runs/second-model/results.jsonl`, its samples 1 and 2 from
`runs/second-model-samples/results.jsonl`).

| output tokens (thinking included), of the 121 problems | sample 0 | sample 1 | sample 2 |
|---|---:|---:|---:|
| Claude Sonnet 5.5 | 187,695 | 191,139 | 203,797 |
| Claude Haiku 5.5 | 463,944 | 448,101 | 456,577 |

Sonnet's samples 1 and 2 are the report's own counts, and both sample-0 counts are
`results/second_model.json`'s; Haiku's samples 1 and 2 are new here. Every sample of either
model read the same 269,244 input tokens.

**What it changes.** No number in the report. Sonnet wrote fewer output tokens than Haiku in
every sample, as in the second-model study.

The count, from the repository's root:

```bash
python - <<'EOF'
import json
problems = json.load(open("runs/second-model-samples/manifest.json"))["problems"]
def latest(path, samples):
    found = {}
    for line in open(path):
        e = json.loads(line)
        if (e["kind"] == "item" and e["condition"] == "single-shot"
                and e["problem_id"] in problems and e["sample"] in samples):
            found[e["problem_id"], e["sample"]] = e
    return found
haiku = latest("runs/followup-test/results.jsonl", (0, 1, 2))
sonnet = latest("runs/second-model/results.jsonl", (0,))
sonnet |= latest("runs/second-model-samples/results.jsonl", (1, 2))
for name, items in (("sonnet", sonnet), ("haiku", haiku)):
    for s in (0, 1, 2):
        print(name, s, sum(e["output_tokens"] for (_, k), e in items.items() if k == s))
EOF
```

## Notes on the run (not deviations)

- **One command, one pass, nothing re-run.** The owner ran it from their terminal at tag
  `second-model-samples-freeze` (commit `28448e4`), with a clean tree and the freeze's
  fingerprint (the run line in `runs/second-model-samples/attempts.jsonl` records all three;
  the manifest's digest is the approval's), on 2026-11-23 from 22:32 to 23:08 Eastern time
  (03:32 to 04:08 UTC on the 24th), so after the freeze and the same evening, as section 6's
  "now" says. All 242 calls ended with a reply on their first try: no API error, no retry
  wait, no resume pass.
- **Sent as frozen.** Every one of the 242 requests stored in the run's cache is byte for byte
  the request the tag's code builds for its problem (`formulate.build_request`, Sonnet's), each
  under its sample's salted key, and the calls ran in the planned order (the follow-up's run
  order, sample 1 then sample 2 for each problem). Stop reasons: 241 `end_turn`, 1
  `max_tokens`, no refusal.
- **Paid: $5.0263** (`runs/second-model-samples/spend.jsonl`: 242 calls, every one
  `claude-sonnet-5-5`): $2.4499 for sample 1 and $2.5765 for sample 2, against the $7.00 cap;
  section 6 expected about $4.83. The most expensive call, $0.1637, was the reply cut off at
  `max_tokens`. Costs are at `pricing.PRICES` as checked on the pricing page on 2026-11-22.
- **The checkpoint** (the checkpoint line in `runs/second-model-samples/results.jsonl`): the
  first 10 problems' 20 calls cost $0.3304 and projected $4.00 in all, 0.80 of what the run
  cost, so it continued. The spend never came near the cap.
- **The same environment as both earlier runs:** Python 3.13.7 on macOS 26.6.2 (arm64), and
  the pipeline's packages at the versions section 3 lists.
- **The report and the commit.** The frozen analysis wrote `results/second_model_samples.json`
  at the tag (`python -m opt_agent.second_model_samples_report`), and the owner committed it with
  the run in `812b92c`, whose parent is the tag's commit and which adds only
  `runs/second-model-samples/` and that file; `runs/second-model` and
  `results/second_model.json` are untouched. With no API key, `scripts/reproduce.py` replays
  all 242 answers from the run's cache through the tag's code, every recorded field back, and
  rebuilds the file byte for byte (checked on 2026-11-29, here and in CI's reproduce job).
- **Before the freeze:** a first approval (`5c87eb4`, on `276b52a`) was superseded before
  anything was pushed or tagged, after a test found that the analysis recorded the run
  directory's path; the tagged freeze is the second (`28448e4`, on `660e7f8`), and the
  pre-registration's text is the same in both.
