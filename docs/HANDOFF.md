# Handoff (2026-11-30)

Read CLAUDE.md first (rules, budget, gotchas), then this file: where things stand, every
open item, and the environment. A new session needs nothing else; the full record of
decisions is `docs/HISTORY.md` (to M8) and the decision logs at the end of this file.

## Start here (a new session)
1. `source .venv/bin/activate` (`python` isn't on the path without it), `unset
   ANTHROPIC_API_KEY`, then `git status` and `git log --oneline -5`: the tree should be clean
   at the last commit on `main`, pushed, with CI green (its status: see Environment).
2. **Where things stand: the resampling study is done; R1 is supported.** Its paid run (the
   owner's, from their terminal, 2026-11-19, `runs/resampling`, $1.4884 of its $3.00 cap)
   and its analysis (2026-11-20) are committed: `results/resampling.json` (the frozen
   analysis's report), `docs/resampling/RESULTS.md`, and one deviation that changes no number
   (`docs/resampling/DEVIATIONS.md`: the frozen `main()` couldn't write its JSON, so
   `scripts/resampling_results.py` writes it). The README reports it in a Results subsection
   checked against that file. `python -m opt_agent.resampling_freeze` must still say the tag
   verifies (the inputs at HEAD stop matching once `src/opt_agent/` changes, as for the other
   two studies).
   - **ADR-0009 is done and measured on dev** (2026-11-20, open item 16): for an integer
     program, the explainer gets the solver's own test of what limits the answer. The owner
     regenerated the dev explanations with it (`runs/explain-dev-limits`, $0.0358), and
     `docs/analysis/limits_claims.md` compares the two runs (exploratory). The headline, since
     the owner's call of 2026-11-21: the integer programs' explanations with a false claim of
     any kind went 21 → 10 by the explanation checker's blind labels (ADR-0009's update; the
     rule's count, the headline before, doesn't measure the regenerated text).
   - **The second-model study is done; S1 is inconclusive** (run by the owner on 2026-11-22,
     both stages, $5.7177; analyzed the same day). The numbers are in
     `results/second_model.json` (the frozen analysis's report, which `scripts/reproduce.py`
     rebuilds byte for byte from `second-model-freeze-2`); the write-up is
     `docs/second_model/RESULTS.md` (rendered from it by `scripts/second_model_results.py`), with
     one deviation that changes no number in the report (`docs/second_model/DEVIATIONS.md`; a
     second, Sonnet's p90 in the README's cost table, was removed on 2026-11-23). The
     README has a Results subsection, two rows in the cost table and an updated "One model"
     limitation, all checked by tests.
   - **The second-model samples study is done; S2 is not supported** (run by the owner on
     2026-11-23, 242 calls, $5.0263; committed with its report on 2026-11-29 in `812b92c` and
     analyzed the same day; open item 23): Claude Sonnet 5.5's single-shot samples 1 and 2 on
     the same 121 problems, so each model has three, compared by the follow-up's sign-flip test.
     The numbers are in `results/second_model_samples.json` (the frozen analysis's report, which
     `scripts/reproduce.py` rebuilds byte for byte from `second-model-samples-freeze`); the
     write-up is `docs/second_model/SAMPLES_RESULTS.md` (rendered from it by
     `scripts/second_model_samples_results.py`), with one deviation that changes no number
     (`docs/second_model/SAMPLES_DEVIATIONS.md`). The README has a Results subsection and the
     "One model" limitation covers both comparisons; the first screen's paragraph says five
     studies, and since 2026-11-30 (the owner's request) its third headline bullet compares the
     two models, three samples each; ADR-0009's 21 → 10, the bullet it replaced, is in the
     Results section (open item 22, done).
   - **The demo's disagreement badge** (2026-11-20; "Current state") has a fifth example
     chosen to show its warning ("Freight cars", from the resampling run, its own replies),
     and since the owner's refresh (2026-11-21, $0.0136) every example compares five samples
     and the direct answer (`pipeline.REFRESHED` on): the four written ones agree.
3. Read "Open items" below. Everything else is optional or the owner's.
4. Before committing: `ruff check . && ruff format --check .`, `python -m mypy`, and
   `HYPOTHESIS_PROFILE=ci python -m pytest` (about 3 minutes; with all the data here, nothing
   skips). After a change under `src/opt_agent/`, `python scripts/reproduce.py` (about 5
   minutes, no key; it once took 39 on a busy machine) must still say every answer replays
   and all 9 files match.

## Current state
- **Everything is committed and pushed** (`main`, 2026-11-30; tags `m6-freeze`,
  `amendment-3`, `amendment-4`, `amendment-5`, `followup-freeze`, `resampling-freeze`,
  `second-model-freeze`, `second-model-freeze-2`, `second-model-samples-freeze`), and CI's
  jobs (test on 3.12 and 3.13, types,
  reproduce, demo-image, pictures, plugin, static-demo, deploy-pages) pass on the last commit.
  The only API calls since 2026-11-15 are the owner's paid runs: $0.0399 (2026-11-19, open item
  14), the resampling study's $1.4884 (2026-11-19), ADR-0009's $0.0358 (2026-11-20), the demo's
  refresh, $0.0136 (2026-11-21), the second-model study's $5.7177 (2026-11-22), and the
  samples study's $5.0263 (2026-11-23).
- **The resampling study: done, R1 supported** (run 2026-11-19, analyzed 2026-11-20; "Start
  here", step 2). The pre-registration is `docs/RESAMPLING_PREREGISTRATION.md` (approved by
  the owner with three edits), the runner `src/opt_agent/resampling.py`, the analysis
  `src/opt_agent/resampling_report.py`, the gate `src/opt_agent/resampling_freeze.py`; the
  freeze is `docs/resampling/FREEZE.json` at the tag `resampling-freeze`. The run is committed
  (`runs/resampling`, its cache included); `scripts/resampling_results.py` writes
  `results/resampling.json` with the frozen `build()`'s report and renders
  `docs/resampling/RESULTS.md` from it; `scripts/reproduce.py` replays the run from its cache
  and rebuilds both files in the tag's own tree. The numbers are in those files; the run's
  notes (one pass, the cost, the three commits made during it) are in
  `docs/resampling/DEVIATIONS.md`.
- **ADR-0009, what limits an integer program** (2026-11-20, the owner's request;
  `docs/adr/0009-what-limits-an-integer-program.md`). For a verified integer optimum about to
  be explained, `limits.constraint_limits` solves again without each constraint and with its
  limit one unit further out (CBC and HiGHS must agree, and the arithmetic checks pass;
  otherwise null), and the explainer's facts carry the result with one more paragraph of the
  system prompt. An LP's request, and any request without limits, is byte for byte the old
  one, so every cached explanation still replays; the demo's two integer examples were
  re-explained with limits in the owner's refresh (2026-11-21), so `pipeline.EXPLAIN_LIMITS`
  is on. The dev
  explanations' regeneration is `scripts/paid_explain_limits.py` (the owner's paid run; its
  `--plan` gives the calls and the worst case); the owner ran it on 2026-11-20
  (`runs/explain-dev-limits`, 73 calls, $0.0358). **Measured on dev, exploratory.**
  **Headline: 21 → 10** integer-program explanations with a false claim of any kind, by the
  explanation checker's blind labels (`docs/analysis/limits_checker.json`; the owner's call,
  2026-11-21, for everywhere the result is stated, and `tests/test_explanation_checker.py`
  checks it). It replaced the IP slack check's rule (`docs/analysis/limits_claims.md`,
  `scripts/limits_claims.py`), whose count was the headline from 2026-11-20: against those
  labels the rule doesn't measure the regenerated text (ADR-0009's update and
  `review/explain_dev_limits/RESULTS.md`, both written from that record).
- **The demo's disagreement badge** (2026-11-20, the owner's requests, after R1 was supported).
  In the Flags card (outside the README screenshot's clip, so `docs/demo.png` is unchanged),
  each verified answer shows "Samples disagree — lower confidence" or "Samples agree", what it
  compared, the study's measured precision, recall and base rate, and a link to
  `docs/resampling/RESULTS.md`. The counts are `pipeline.MEASURED`, copied because the image
  has no `results/`, and `tests/test_demo.py` checks them against `results/resampling.json`.
  The flag is the study's (`pipeline.disagreement`, its rules and its `all_agree` and
  `same_answer`): the answer and the other formulation samples must agree, and so must Claude's
  direct answer. Each example replays with the settings its replies were made with
  (`pipeline.profile_for`). **"Freight cars"** (the owner's request): the follow-up's test
  problem `complexlp:195`, chosen to show the warning, replaying six of the resampling run's
  own replies (samples 3 to 7 and the no-solver answer; no checklist or explanation, which the
  study never asked for): verified, flagged and wrong (5,875 against the key's 11,370). It's
  licensed text (`DATA_NOTICE.md`; the page shows its source) and an exception to "demos use
  dev problems only" (CLAUDE.md). The four written examples compare five samples and the
  direct answer since the owner's refresh (2026-11-21, open item 19), and all agree: paint
  1,600, baristas 16, crates 2,370, feed 370, every sample and the direct answer alike.
- **The explanation checker's finding** (2026-11-19, exploratory, Claude's labels, not a
  person's: `docs/analysis/explanation_checker.md` and its JSON). On NL4Opt's dev split no
  explanation used a wrong number, so the number check had nothing to catch (its few flags
  were correctly computed numbers); but about a quarter of the explanations made a false claim
  with every number correct, nearly all about integer programs: a constraint with slack called
  "not limiting" when dropping it changes the integer optimum. No number check can see that;
  open item 16 is what to do about it. The README's limitations say so in an exploratory
  bullet checked against the JSON.
- **The IP slack-claim check** (2026-11-19, exploratory, Claude's labels:
  `docs/analysis/ip_slack_check.md`, `scripts/ip_slack_check.py` and its JSON). From the saved
  dev explanations only, each claim that a constraint doesn't limit an integer program's answer
  (or isn't binding) is tested by solving the model again without it, CBC cross-checked by
  HiGHS. Its rule and flags were committed and pushed (`4b6acd0`) before its one score against
  the 88 labels; the numbers are in its JSON, and its doc says what it misses. No README claim
  changed. It ran while the owner's paid resampling run was going (started 2026-11-19 in this
  checkout, `runs/resampling`): nothing the resampling freeze checks was touched.
- **The second-model study: done, S1 inconclusive** (the owner's seven decisions and
  Amendment 1, 2026-11-22; run by the owner the same evening, $5.7177 for both stages; open
  item 21). The run (`runs/second-model`, its cache included) and the frozen analysis's report
  (`results/second_model.json`) were committed together by the owner (`a78a2af`); CI's
  reproduce job replays all 242 answers and rebuilds the report byte for byte. The write-up:
  `docs/second_model/RESULTS.md`, rendered from the report by `scripts/second_model_results.py`
  (`tests/test_second_model_results.py` checks it's current and that the verdicts follow section
  4), and `docs/second_model/DEVIATIONS.md` (one deviation, which changes no number in the
  report: the frozen analysis doesn't count stage 2's cut-off replies, so that file does, from
  the run's records; a second, Sonnet's p90 latency in the README's cost table, checked against
  `results/headline.json` rather than `results/second_model.json`, was removed on 2026-11-23 by
  dropping that number; plus notes on the run). RESULTS.md has one post hoc sentence under
  stage 2 (the owner's request, 2026-11-23): its numbers are counted from the run's records into
  `docs/second_model/no_answer.json` by the same script, and tests check both. The README:
  a "Second model" Results subsection, checked against the report (`tests/test_readme_numbers.py`,
  which now also reads its paired differences in points, times 100), two Sonnet rows in the
  cost and latency table (`scripts/headline.py`, Sonnet's totals and medians checked against the
  report; with no p90 since 2026-11-23, and the two rows checked against the report directly
  too), and the "One model" limitation. What was built before the run: the runner
  `src/opt_agent/second_model.py` (two stages; the cost guard: hard caps of $11.00 for stage 1
  and $13.50 for both, and each stage's 10-problem checkpoint), the gate
  `src/opt_agent/second_model_freeze.py` (`ready()`: the tag exists, holds the approval, and
  the inputs match; the first tag must still hold the first approval), the analysis
  `src/opt_agent/second_model_report.py` (tested on fake answers), the power
  `docs/second_model/power.md` (`scripts/second_model_power.py`, exact, for S1), and
  `scripts/reproduce.py`'s step, which replays both stages and rebuilds
  `results/second_model.json` in the tag's tree once `runs/second-model` is committed (until
  then it says "not run yet"; a test runs the whole path on a fake run of both stages on all
  121 problems). Before each freeze, every Haiku request (both conditions, for the amendment)
  was checked byte for byte against the one its run sent, and Haiku's sample-0 answers
  replayed through this code with every recorded field back. `pricing.PRICES` has Sonnet 5.5
  ($2 / $10 per million input / output tokens, checked 2026-11-22). Claude made no API call.
- **The README's first screen** (2026-11-19, the owner's request): a 3-line summary, a
  headline figure (`docs/headline.png`: NL4Opt's accuracy per condition and the follow-up's two
  pre-registered differences, with 95% intervals) and a cost and latency table (per answer:
  cost, median and p90 latency), all from `scripts/headline.py`. The figure's numbers are
  copied from the two results files; the table's are computed from the committed test runs'
  logs, which give each condition's total cost and median latency exactly as the results files
  do (the script refuses otherwise), and land in `results/headline.json`. Tests check the record
  (`tests/test_headline.py`) and the README's table against it (`tests/test_readme_numbers.py`,
  `TABLE`: a new exception to the README-number rule, on the owner's request); CI's `pictures`
  job draws the figure. `scripts/reproduce.py` is unchanged.
  **Reordered on 2026-11-22** (the owner's portfolio pass): one plain-English sentence, the
  demo link, the figure, then three headline bullets (NL4Opt's 96.4%, the resampling flag, and
  ADR-0009's 21 → 10, the last labeled "Exploratory" and checked against
  `limits_checker.json` as a third `EXPLORATORY` bullet). The accuracy table, the +6.3 pp,
  the cost and latency table and the demo screenshot follow, so CBC, Holm and McNemar are off
  the first screen. Since 2026-11-22 the cost table has two Claude Sonnet 5.5 rows (the
  second-model study's two stages), below the first screen.
  **The third bullet, changed on 2026-11-30** (the owner's request, open item 22): it now
  compares the two models with three samples each: the shares of answers right and the
  pre-registered p from `results/second_model_samples.json`, and Sonnet's price per token and
  cost per right answer as multiples of Haiku's from `results/headline.json`'s `models`, which
  `scripts/headline.py` computes from the runs' logs (each sample's total checked against the
  results file that reports it, where one does, and every answer's cost against its tokens at
  `pricing.PRICES`). `tests/test_readme_numbers.py` checks it against those two parts
  (`MODELS_BULLET`). ADR-0009's 21 → 10 bullet moved, word for word, to a Results subsection,
  "Explanations (exploratory)", still checked against `limits_checker.json`, and a test keeps
  it in the Results section. At 1440x900 the title, badges, sentence, demo link, figure and
  three bullets still fit: in a preview (the method of 2026-11-22: GitHub's markdown API,
  GitHub's README styles, a 924 px box) the bullets end at 768 px, and at the live page's
  README width (838 px) the new bullet takes 3 lines, as the old one did, so the bullets end
  787 px below the README box's top, as before (the paragraph under them, at 899 px).
- **The polish list of 2026-11-18** (the owner's; each item its own commit, CI green each
  time, no API calls; decisions at the end of this file):
  - **The static demo** (item 1): `scripts/static_demo.py` builds the examples page as a
    static site from the demo app's own responses, CI's `static-demo` job checks it in
    headless Chromium, and `deploy-pages` publishes it from `main` to
    `https://max25r.github.io/opt-agent/` (linked at the top of the README) once Pages is
    on. ADR-0008 records why.
  - **The code tour** (item 2): `docs/DESIGN.md` opens with "Read the code in 10 minutes",
    six modules in the order one problem meets them, each opening with a docstring that says
    what it does and why (`agent.py`, `schema.py`, `solver.py` and `verify.py` got fuller
    ones; docstrings only). `tests/test_code_tour.py` keeps its links and docstrings current.
  - **The ADRs** (item 4) were already in `docs/adr/` (0001-0007); 0008 came with item 1.
  - **The README's fresh read** (item 3): tighter where it repeated itself or ran long, with
    no claim or number added or changed; the static page's note is shorter too.
  - **Five proposed next steps** (item 5): open item 14, none started.
- **The owner's list of 2026-11-19** (each item its own commit, CI green each time):
  - **Pages** (item 0): on, and the static demo is live (open item 13).
  - **The disagreement detector** (item 1): `docs/analysis/disagreement_detector.md`. Its
    rules were committed and pushed (`50b30f2`) before its one run; the run (no API calls)
    is in `disagreement_detector.json`, and `scripts/disagreement_detector.py` refuses to run
    again. Exploratory. Every signal passed its pre-declared real-signal rule on the
    follow-up, so the doc proposes a pre-registered resampling study (open item 15). No
    README claim changed, so no limitations line was added.
  - **The Agent Skill** (item 4): `skills/opt-agent/` (`SKILL.md` and two scripts that need
    only PuLP 4 and SciPy), tested on the paint example's cached replies
    (`tests/test_skill.py`), mentioned in the README, and listed in the repository's own
    plugin marketplace (`.claude-plugin/marketplace.json`).
  - **The README's exploratory detector line** (owner, 2026-11-19): one Limitations bullet
    labeled "Exploratory", its numbers checked against `docs/analysis/disagreement_detector.json`
    by `tests/test_readme_numbers.py` and left out of the results-file check (CLAUDE.md's hard
    rule names the exception).
  - **Item 3, after the owner's paid run** (2026-11-19, $0.0399 on 103 calls, ledger
    `logs/spend/paid-2026-11-19.jsonl`): the explanation checker's evaluation is written up
    (`docs/analysis/explanation_checker.md`, its JSON and `scripts/explanation_checker.py`;
    the run is committed in `runs/explain-dev/`, pruned to the 180 replies it replays, and the
    labels in `review/explain_dev/`), and the README's limitation says what it found, in an
    exploratory bullet checked against its record. The fix-step example: none of the 15 tries
    failed its first attempt, so nothing was added to the demo
    (`docs/analysis/fix_step_tries.json`; ADR-0007's action item stays open).
  - **The plugin marketplace and Agensi** (later list): CI's `plugin` job installs Claude
    Code 2.1.311, validates `.claude-plugin/marketplace.json` and installs the skill from it
    as the README says; the skill's scripts are executable, as Agensi asks (open item 17).
  - **The resampling study** (later list): drafted, approved by the owner with three edits,
    built (runner, analysis, gate, tests) and frozen at `resampling-freeze`; run by the owner
    and analyzed on 2026-11-20 (above).
  - **The paid command** (item 2, run by the owner on 2026-11-19): `scripts/paid_dev_and_demo.py`.
    Part 1 explains every verified single-shot answer on NL4Opt's dev split (all 92
    formulations replay from `runs/dev-1`; 88 explanation calls) for the explanation
    checker's study, whose protocol was committed first (`docs/analysis/explanation_checker.md`).
    Part 2 tries three candidate examples (`demo.examples.FIX_STEP_CANDIDATES`, each with a
    units or percentage trap and a hand-checked answer) for one whose first model fails and
    whose revision is verified and right. `--plan`: worst case $0.75 + $0.37, expected about
    $0.09; hard cap $0.30. Prices re-checked on the pricing page (2026-11-19): unchanged.
- **Since 2026-11-16** (the owner's list of 2026-11-17, each item its own commit, CI green
  each time; no API calls):
  - CI's jobs have `timeout-minutes` as a hang guard (10; 30 for reproduce), and a new
    `types` job runs mypy on `src/`. The reproduce job runs the whole suite under coverage
    and fails if the README's coverage badge (`docs/badges/coverage.json`,
    `scripts/coverage_badge.py`) is more than a point off. mypy and coverage come from the
    optional `requirements-checks.lock`.
  - **Two exploratory, post hoc analyses** in `docs/analysis/` (the numbers are in their own
    JSON files; nothing in them is a result of record): why every wrong answer of the solver
    conditions was wrong (`failure_types.md`: a taxonomy committed before classifying, and
    the classifying is Claude's, not a person's), and a silent-failure detector whose rule
    was committed before its one run (`silent_detector.md`; it refuses to run again).
  - The README's architecture diagram follows problem, Claude, model, CBC, checks,
    explanation; `docs/adr/` holds retrospective decision records.
  - The owner's interview notes are in `private/` (git-ignored, never committed).
  - The final review's nice-to-have items are done (item 7).
  - Later on 2026-11-18 (the owner's second list): the two bugs mypy found are fixed (item 8);
    the failure-type figure's legend is below the plots; wherever the answer-key-dispute share
    appears, it leads with problems (13 of the 35 follow-up problems with a wrong answer, 8 of
    M6's 18; the failure-type table counts problems before answers) and says an LLM judge
    flagged them, not verified by a person; and `docs/analysis/dispute_spotcheck.md` lists 10
    disputed follow-up problems (seeded) for a person to check (item 9). The owner's wording
    rule: a dispute share always leads with the problem count and its denominator, and frozen
    files keep their wording.
- **M7's demo and M8 are done** (2026-11-15): the demo (`src/opt_agent/demo/`, Docker, CI),
  `scripts/reproduce.py` (every number replayed and rebuilt from the tags, in CI) and the
  rewritten README. The decisions are at the end of this file.
- **M6 is done and frozen.** Tag `m6-freeze` = `8f522c0`, the commit both test runs ran on.
  Result of record: the pre-registered strict accuracy (`results/eval.json`). The M6 reports and
  `results/eval.json` rebuild byte-identical from the tag (`scripts/reproduce.py`, in CI;
  checked again from a fresh clone on 2026-11-15).
- **Amendments:** 1 and 2 are in the frozen `docs/PREREGISTRATION.md`; 3, 4 and 5 are in
  `docs/amendments/`, tagged.
- **M7, the follow-up study: done.** On LLM4OR's cleaned ComplexLP (86) and IndustryOR (42),
  128 problems, 3 samples, 4 conditions (baseline, single-shot, self-correction, checklist
  revision), Claude Haiku 5.5.
  - **Pre-registration** `docs/FOLLOWUP_PREREGISTRATION.md`, approved and frozen 2026-11-13
    (`docs/followup/FREEZE.json`, approval at `f2bd2e3`; tag `followup-freeze` = `f36e812`).
  - **Run** `runs/followup-test` (committed, commit `7cfe7bb`): one pass at `f36e812`, clean
    tree, fingerprint equal to the approval's; 1536 answers, 0 errored; $2.7176 on 1252 calls.
  - **Results** (primary: the unexposed problems): H2, single-shot minus baseline,
    **detected** on the sign-flip test, though McNemar on majority isn't significant and
    part of it comes from baseline replies cut off at max_tokens; H1, checklist revision
    minus single-shot, **inconclusive**. The numbers are in `results/followup.json` only
    (rendered in `docs/followup/RESULTS.md` and the README).
  - **Write-up:** `docs/followup/RESULTS.md` and the README's "Harder problems" subsection,
    every number from `results/followup.json` (`scripts/followup_results.py`), checked by
    `tests/test_readme_numbers.py` and `tests/test_followup_results.py`.
  - **Deviations** (`docs/followup/DEVIATIONS.md`): 2, the 5b key-dispute check **wasn't
    performed** (owner, 2026-11-15, for time, before any encoding or judging): no
    corrected-key row, the raw keys are the result of record, and the 15 trigger problems
    are listed by label; whether any are key errors is unknown. 1 (Gemini JSON encodings)
    is superseded by 2. The dispute plan (`review/followup_disputes/README.md`) is marked
    not run; its packets are git-ignored and `scripts/historical/dispute_packets.py` is kept.
  - **Run notes** (`docs/followup/RUN_NOTES.md`): HiGHS's debug print, and where problem text
    is committed.
  - **Dev:** `docs/FOLLOWUP_DEV_LOG.md` (checklist revision 1; revision 2 unused; the smoke
    run; the bug fixes made before the freeze, including CBC's optimum at an infeasible point).
- **Data notice** (`DATA_NOTICE.md`, linked from the README's "License and sources"
  section; `LICENSE` is the plain MIT text, so GitHub detects it): MIT covers the code only. `runs/` holds problem text and answers from Mamo
  ComplexLP (CC BY-SA 4.0) and ORLM's IndustryOR (CC BY-NC 4.0), as cleaned by LLM4OR at
  `75962df` (no license stated), plus NL4Opt (MIT). History was kept (owner, 2026-11-15):
  rewriting it would break `followup-freeze` and the commit in `FREEZE.json`.
- **Spend:** $5.47 of the $20 credit ($0.98 before the follow-up, $0.1775 for the
  condition-4 dev smoke run, $2.7176 for the test run, $0.0139 for the demo examples'
  replies, $0.0399 for the paid run of 2026-11-19, ledger
  `logs/spend/paid-2026-11-19.jsonl`, and $1.4884 for the resampling study's run, ledger
  `runs/resampling/spend.jsonl`, and $0.0358 for ADR-0009's dev regeneration, ledger
  `runs/explain-dev-limits/spend.jsonl`, and $0.0136 for the demo's refresh, ledger
  `logs/spend/demo-examples.jsonl`), and since then $5.7177 for the second-model study's run
  (2026-11-22, ledger `runs/second-model/spend.jsonl`), and $5.0263 for the samples study's
  run (2026-11-23, ledger `runs/second-model-samples/spend.jsonl`): $16.21 in all. The owner
  reported about $8.80 left before the samples run, so about $3.77 now, expiring soon; neither
  run hit a monthly limit, so ask the owner what the limit is before relying on it. The owner
  asked for no further paid runs to be proposed (2026-11-29).

## Open items
1. ~~M7 demo~~ and ~~M8's README and reproduce script~~: done 2026-11-15.
2. **Left for the owner, on GitHub:** the repository's description and topics (its
   settings). Suggested: the description from `pyproject.toml`, and the topics `llm`,
   `operations-research`, `linear-programming`, `evaluation`, `claude`. The earlier audit's
   docs fixes (`docs/audit/2026-11-review.md`, section 5) are done, except renaming the
   `owner` source of the 4 rule-set `either` labels: that changes `integrality.json`, an
   input of the frozen answer key, so it's left as is (`docs/DESIGN.md` explains them).
2a. ~~The README's screenshot~~: done 2026-11-15. It's `scripts/screenshot.py`'s own output
   from the owner's Mac, byte-stable (`test_the_picture_is_byte_stable`); `frame()`'s rules
   and what CI's Linux fonts taught it are in the script and `tests/test_screenshot.py`, and
   CI's `pictures` job checks a Linux capture's margins (artifact `demo-screenshot`).
3. ~~A CI check of the `followup-freeze` tag~~: done 2026-11-15 (`followup_freeze.tag_problems`,
   see "Decisions made without the owner" below).
4. ~~`amendment-5.md`'s status line~~: fixed 2026-11-15 (only that line, as for Amendment 4).
5. **Known and unfixed since M6** (the one list; CLAUDE.md points here): the integrality
   rule matches ingredient names (`docs/amendments/DEVIATIONS.md`, section 3);
   `DEV_WALKTHROUGH.md` predates the owner's milestone 3 corrections (whether to regenerate
   it is the owner's call); no Farkas certificate for infeasible LPs; the agent CLI needs a
   key even when every call is cached (the demo's examples mode and `scripts/reproduce.py`
   don't).
6. **Optional, exploratory only:** the 5b check could still be run later
   (`review/followup_disputes/README.md`), at the commit its script ran at
   (`scripts/historical/README.md`); anything it found would be post hoc, never the result
   of record. The failure-type analysis is a reason to: an LLM judge (Claude) flagged the key on 13
   of the 35 follow-up problems with a wrong answer, not verified by a person, some checkable
   by arithmetic (the routing keys that are two separate round trips;
   `docs/analysis/failure_types.md`). `docs/analysis/dispute_spotcheck.md` draws 10 of the
   disputed problems (seeded) for a person to check first.
7. **The final review** (2026-11-15): `docs/audit/2026-11-final-review.md`. Its mechanical
   fixes, its must-fix items (M1-M5) and its should-fix items (S1-S11) are done, on the
   owner's go-ahead (2026-11-16), except what only the owner can do (item 2) and what would
   change frozen inputs. Its nice-to-have items are done (2026-11-18), except the two it
   marks as notes: stale status lines in frozen or tagged files, and the lightweight
   `followup-freeze` tag (no tag is rewritten). Its status line says so.
8. ~~Two possible bugs mypy found~~: fixed 2026-11-18, each with a regression test, and
   neither affected the studies. `integrality.Integrality` refuses a judges' label without
   `replaced` (`packets.claude_label` returned None for one, which the agreement statistic
   would have counted as a disagreement), and `solver.solve` returns ERROR, a loud failure,
   when CBC leaves an LP's constraint without a dual (it raised a TypeError that would end a
   run). The evidence: every judges' label in the committed data keeps `replaced` (all 40 in
   the blind sample, the statistic's only input); an instrumented replay of the three
   committed runs in their tags' trees found no unset dual in 2,726 LP solves (16,309
   constraints) and no difference; `scripts/reproduce.py` matches; and the ground truth and
   perturbed splits rebuild byte for byte with the fixed solver.
9. **The dispute spot-check, for a person** (the owner or a teammate; not Claude):
   `docs/analysis/dispute_spotcheck.md` has an empty verdict column for 10 problems (key
   wrong, model wrong, both defensible, can't tell). Filling it in is the cheapest step
   toward item 6. It's exploratory: a verdict never changes a result of record. Only the
   verdict column is edited by hand: `python scripts/dispute_spotcheck.py` keeps the
   verdicts when it writes the doc again, and `tests/test_dispute_spotcheck.py` checks the
   rest against the script's output (when LLM4OR's data is present).
10. **A latent quirk, unfixed (owner's call):** `packets.claude_label` returns `either` for the
   owner's 4 `either` labels, though their `replaced` holds Claude's label. None is in the
   blind sample, the agreement statistic's only input, so no number depends on it; a fix
   (`return label.replaced` whenever it's set) would change no result.
11. (Closed 2026-12-06. The number stays, so later items keep theirs.)
12. **ADRs:** `docs/adr/` holds the retrospective 0001-0007, 0008 (the static demo,
   2026-11-18), 0009 (what limits an integer program, 2026-11-20) and an index (`README.md`);
   add a new one for any new design decision.
13. ~~Turn on Pages~~: done 2026-11-19 by the owner (Settings > Pages > Source: GitHub
   Actions), then a manual CI run on `365d23e` deployed it. Checked through the public API
   and a browser: every job of that run passed, `deploy-pages` included, and
   `https://max25r.github.io/opt-agent/` serves the static demo, stamped `365d23e`, all four
   examples verified and matching. Every push to `main` now redeploys it. (The public
   `GET /repos/.../pages` answers 404 without a token, so it can't show whether Pages is on;
   CI's check sends the job's token.)
14. **The proposals of 2026-11-18** (item 5 of the polish list), where each stands:
   1. A person fills in the dispute spot-check (item 9): **open**, 1-2 hours, $0. An LLM judge
      flagged the key on 13 of the 35 follow-up problems with a wrong answer, not verified by
      a person.
   2. A demo example whose first model fails: **tried, none found** (the owner's paid run of
      2026-11-19, `scripts/paid_dev_and_demo.py` part 2): three candidates with units or
      percentage traps (`demo.examples.FIX_STEP_CANDIDATES`), five samples each, and all 15
      first models were right (`docs/analysis/fix_step_tries.json`), so the demo is
      unchanged and ADR-0007's action item stays open. Another try needs a trap Haiku
      actually falls into (a paid run, the owner's).
   3. Sample agreement as a silent-failure signal: **done, exploratory**, as the disagreement
      detector (`docs/analysis/disagreement_detector.md`); it led to item 15.
   4. The explanation checker evaluated on dev: **done, exploratory**
      (`docs/analysis/explanation_checker.md`; the finding is under "Current state"; open
      item 16 follows from it).
   5. A second model under its own pre-registration and cap (ADR-0006's ladder): **done** as
      the second-model study (item 21).
15. ~~The resampling study~~: run (the owner's, 2026-11-19) and analyzed (2026-11-20); R1
   is supported ("Current state").
16. **The explanation checker's blind spot** (from item 14.4; ADR-0004, action item 3): false
   claims about slack in integer programs. Options: a check that tests each "not limiting"
   claim by re-solving without the constraint: **done, exploratory** (2026-11-19,
   `docs/analysis/ip_slack_check.md`; its numbers are in its JSON): it finds a claim only when
   its rule can parse it from the free text, which is its weak part. Computing each
   constraint's effect with the solver and giving the explainer those facts: **done** as
   ADR-0009 (2026-11-20), regenerated and compared on dev (exploratory,
   `docs/analysis/limits_claims.md`); its open steps are refreshing the demo's two integer
   examples (open item 19's paid run) and the Agent Skill. Not started:
   placeholders instead of free-form explanations; or telling the explanation prompt that slack
   doesn't mean "not limiting" in an integer program (a prompt change: dev only, and a new
   evaluation).
17. **The Agensi listing:** the owner uploads `skills/opt-agent/` to agensi.io by hand (its
   format: `name` equals the folder, a short description, executable scripts; all done).
   The repository's own plugin marketplace stays while CI's `plugin` job passes.
   **Anthropic's plugin directory** (2026-12-07): `skills/opt-agent/` now has what the
   directory needs (its own `.claude-plugin/plugin.json`, a README and a LICENSE), and
   `claude plugin validate --profile directory` passes with one warning, no icon (the portal
   takes an icon only at a plugin's first save, so add one before that if wanted). Not
   submitted. Who can submit (claude.com/docs/directory/publish, read 2026-12-07): Pro, Max,
   Ultra, Team or Enterprise, with Claude for Education not named, and on Team and Enterprise
   only an Owner (or, on Enterprise, a role with the Directory permission). The listing
   belongs to the organization that submits it, and the first organization to submit a
   repository folder holds that listing, so a submission from Northeastern's organization
   would keep it there. **The owner's Northeastern account can't submit** (checked
   2026-12-07, signed in to the portal at claude.ai/directory/manage): it has no access to
   submissions from Northeastern University; an organization owner would have to grant the
   Directory permission, or the owner would switch to a personal Pro, Max or Ultra account.
   Free routes that need no Claude plan: Agensi (above) and claudemarketplaces.com
   (independent, not Anthropic's; submit with a GitHub sign-in, an editor reviews; not listed
   there on 2026-12-07).
18. **The README's exploratory bullets** (the disagreement detector, the explanation checker)
   are checked against `docs/analysis/*.json`, not the results files: the one exception to
   the hard rule (CLAUDE.md). The resampling study's numbers are in
   `results/resampling.json`, and the README's subsection about it is checked against that
   file.
19. ~~The demo's refresh~~: done 2026-11-21. `scripts/cache_examples.py` (the owner's paid run,
   cap $0.15) cached four more formulation samples of each written example (the badge's
   five-sample half) and the two integer examples' explanations with ADR-0009's limits: 18
   calls, $0.0136 (`--plan` had said worst case $0.08, expected about $0.03). "Freight cars"
   needed none. The run landed at 00:20-00:22 EST (an earlier report of it had left nothing
   here), and `pipeline.REFRESHED` turned on; a test refuses it while anything is missing.
20. ~~The explanation checker on ADR-0009's regenerated explanations~~: done 2026-11-21
   (`docs/analysis/limits_claims.md`, last section; `docs/analysis/limits_checker.json`). Four
   blind Claude subagents labeled `review/explain_dev_limits/` in a session (no API call), and
   `scripts/explanation_checker.py score --after` scored it: 22 → 11 explanations with a false
   claim, comparable by the owner's rule (15 of 15 shared LP entries alike). Exploratory,
   Claude's labels. Since the owner's call of 2026-11-21, its integer-program count, 21 → 10,
   is ADR-0009's headline, in place of the rule's. The rule's precision and recall against
   these labels, the pairs (post hoc, the owner's requests) and Claude's reading of what the
   labeled false claims are: `review/explain_dev_limits/RESULTS.md` and ADR-0009's update,
   from the same record.
21. ~~The second-model study~~: run (the owner's, 2026-11-22, both stages, $5.7177 against the
   $13.50 cap) and analyzed (2026-11-22); S1 is inconclusive ("Current state"). What follows is
   how it was set up. Its run moved up from December (Amendment 1: the owner's credit expires
   soon). Pre-registered and frozen on 2026-11-22
   (`docs/SECOND_MODEL_PREREGISTRATION.md`, tag `second-model-freeze`), then amended before any
   call and frozen again (its Amendment 1, `docs/second_model/FREEZE-2.json`, tag
   `second-model-freeze-2`, which gates the run). Stage 1: Claude Sonnet 5.5 single-shot on the
   follow-up's 121 unexposed problems, one sample each, paired with Haiku's single-shot sample 0
   in `runs/followup-test/results.jsonl`; exact McNemar, two-sided; hard cap $11.00. Stage 2
   (secondary): Sonnet's no-solver baseline, only after stage 1 is complete; $13.50 for both
   stages. Each stage stops after its first 10 problems if they project more than its cap.
   Expected about $9.32. Now that it has run, a change under `src/opt_agent/` makes its
   `check()` refuse at HEAD, as for the other studies; `python -m opt_agent.second_model_freeze`
   still verifies both tags, and `scripts/reproduce.py` rebuilds from `second-model-freeze-2`.
22. ~~The README's first screen's three headline bullets~~: decided by the owner on 2026-11-30.
   The third bullet (ADR-0009's 21 → 10, exploratory) is replaced by the two models compared,
   three samples each, and the 21 → 10 bullet moved to the Results section ("Current state",
   the README's first screen). The first two bullets, the figure and the tables are unchanged.
   The paragraph under the bullets was fixed on 2026-11-29, also at the owner's request: it
   said "three studies", and now says five and that, with three samples each, Claude Sonnet 5.5
   was right less often than Claude Haiku 5.5.
23. ~~The second-model samples study~~: run (the owner's, 2026-11-23, 242 calls, $5.0263
   against the $7.00 cap; committed with the frozen analysis's report in `812b92c` on
   2026-11-29) and analyzed (2026-11-29): S2 is not supported ("Start here"). CI's reproduce
   job replays all 242 answers and rebuilds `results/second_model_samples.json` byte for byte.
   What follows is how it was set up (prepared and frozen
   2026-11-23, the owner's design in chat). Claude Sonnet 5.5, single-shot, samples 1 and 2 on
   the second-model study's 121 problems (242 calls), sent as the follow-up sent Haiku's samples
   1 and 2: the same request as sample 0, the cache key salted by the sample, sample 1 then 2 for
   each problem in the follow-up's run order. Into `runs/second-model-samples`; nothing writes
   to `runs/second-model` or `results/second_model.json`. Primary, S2: Sonnet's three samples
   against Haiku's, the follow-up's paired sign-flip test on per-problem scores
   (`followup_report.contrast`), two-sided, alpha 0.05, no Holm; secondary: majority of three
   (exact McNemar) and silent failures over the three samples. Cost guard: hard cap $7.00 and a
   checkpoint after the first 10 problems (20 calls), projecting from token counts only;
   expected about $4.83 from Sonnet's own single-shot costs. The pre-registration discloses
   what was known (the sample-0 result, the sensitivity rows, Haiku's whole side), and
   `tests/test_second_model_samples.py` checks those numbers against the records. Built: runner
   `src/opt_agent/second_model_samples.py`, analysis `src/opt_agent/second_model_samples_report.py`
   (tested on fake answers), gate `src/opt_agent/second_model_samples_freeze.py` (`ready()`;
   before the approval, every request was checked against the ones the two earlier runs sent,
   and all 484 existing answers replayed with every recorded field back), `scripts/reproduce.py`
   and `scripts/replay_run.py`'s step (until the run is committed it says "not run yet"; a test
   runs the whole path on a fake run of all 242 calls). After the run: the owner commits
   `runs/second-model-samples` and `results/second_model_samples.json`; then the write-up, like
   the second-model study's, and the README (its numbers checked against
   `results/second_model_samples.json`, section 7). Claude made no API call.

## Environment (read before running anything)
- **The owner's Mac is Apple Silicon** (`uname -m` says `arm64`), where all four studies ran and
  where CI's `reproduce` job runs (`macos-15`); CBC comes from `cbcbox` 2.929 because later
  builds crash there (CLAUDE.md).
- **No `gh`.** Read CI from the public GitHub API with `curl` and `jq`:
  `api.github.com/repos/Max25R/opt-agent/actions/runs?head_sha=SHA` for the run, then
  `.../actions/runs/RUN_ID/jobs` for each job's name, status and conclusion. In the sandbox a
  command needs the host listed (`api.github.com`; `github.com` for `git push`).
- **CI's jobs:** test (3.12, 3.13), types, reproduce (macOS), demo-image, pictures, plugin
  (Claude Code's CLI validates the marketplace, then the plugin folder with the plugin
  directory's checks, and installs the skill from it), static-demo and deploy-pages (main
  only).
- **The `claude` CLI** is on the owner's Mac (2.1.334 at `~/.local/bin/claude`, seen
  2026-12-07): `claude plugin validate` runs in the sandbox (its telemetry is refused,
  harmlessly), and CI's plugin job replays locally with `CLAUDE_CONFIG_DIR` set to a folder in
  `$TMPDIR`, so nothing touches `~/.claude`.
- **CI waits are capped at 30 minutes** (owner): poll every minute or two; if it isn't done
  by then, stop and report each job's name and status instead of waiting. A normal run takes
  about 10 minutes (the macOS `reproduce` job is the long one). The jobs' `timeout-minutes`
  (10; 30 for reproduce) are a hang guard, not a speed alarm: don't tighten them.
- **Claude Code's sandbox** can't: start a browser (Chromium can't register its Mach port,
  so `scripts/screenshot.py` runs only outside it, or in CI's `pictures` job); open or reach
  local ports (EPERM; the demo is checked in the desktop app's browser pane, or by CI's
  `demo-image` job); or make paid calls (Python's TLS fails with `OSStatus -26276`, and the
  budget rules forbid it anyway: paid runs are the owner's, in their terminal, after
  `--plan`). Changing sandbox settings is the owner's decision.
- **pip in the sandbox** fails TLS too: `pip install --use-deprecated=legacy-certs ...` uses
  certifi's bundle and works.
- **zsh:** write `${tag}:path`, not `$tag:path` (`:s` is a zsh modifier, so `git show
  $t:src/...` silently shows nothing). Use `$TMPDIR` for scratch files, and set
  `MPLCONFIGDIR="$TMPDIR/mpl"` before matplotlib (the home directory isn't writable).
- **Long commands** (the suite, `reproduce.py`, `failure_types.py build`, the ground-truth
  rebuild) take 2-5 minutes: run them in the background, one heavy job at a time.

## Gotchas
- **The analyses' working files** (`review/failure_types/`, git-ignored: they hold problem
  text) come from `python scripts/failure_cases.py` (a replay in each tag's tree, no key);
  `python scripts/failure_types.py build` needs them and the labels there. The detector
  never runs again (`docs/analysis/silent_detector.json` exists); its doc's results section
  rebuilds with `python scripts/silent_detector_report.py`.
- **mypy:** new code must keep `python -m mypy` clean; a `type: ignore` needs its code and a
  reason on the line. The coverage badge moves only when `scripts/coverage_badge.py` is
  rerun after a full suite with all the data, and CI fails if it's more than a point off.
- **All four studies are frozen at their tags, not at HEAD.** Any change under
  `src/opt_agent/` (and to the frozen docs, the lock, `split.json` or the LLM4OR files) makes
  `python -m opt_agent.freeze`, `followup_freeze` and `resampling_freeze` report a mismatch
  (and `resampling.problems`, so `scripts/resampling_results.py`'s build, refuse at HEAD).
  For the follow-up that also means `followup.load_test` raises `FreezeError`, so
  `python -m opt_agent.followup_report runs/followup-test` and `scripts/followup_results.py`
  (the build) stop working at HEAD, as they should. To rebuild, run
  `python scripts/reproduce.py`: it extracts each tag's tree with `git archive` into a
  temporary directory (`opt_agent.frozen`; no worktree, so it works in the sandbox and CI),
  copies in the run files and the LLM4OR data, and runs the tag's own code there.
  The tag checks (`freeze.tag_problems`, `followup_freeze.tag_problems`) read each approval
  and every frozen file from git's objects, so a change at HEAD never fails them.
- **Never edit frozen files:** `docs/FOLLOWUP_PREREGISTRATION.md` (its status paragraph still
  reads like a draft's after the first sentence; leave it), `docs/followup/judge_prompt.md`,
  `docs/followup/FREEZE.json`, `docs/PREREGISTRATION.md`, `docs/FREEZE.json`. Record changes as
  deviations or amendments instead.
- **Tests mustn't assume a freeze state.** Since the follow-up was frozen, tests that need
  "not frozen" point `followup_freeze.FREEZE_PATH` at an empty temporary path (the
  `not_frozen` fixture) or patch `PREREGISTRATION_PATH`; five tests broke on this at the
  freeze and were fixed on 2026-11-15.
- **README numbers:** the NL4Opt results subsection and `docs/EVALUATION.md` come from
  `results/eval.json`, the "Harder problems" subsection and `docs/followup/RESULTS.md` from
  `results/followup.json`, the cost and latency table at the top from `results/headline.json`
  (`python scripts/headline.py` rebuilds it and the figure), and the rest of the README is
  checked against both results files. Write
  results in digits; the test matches by value at the shown precision, and signs count.
- **Problem text is licensed data.** Don't commit new problem text or keys outside `runs/`
  without updating `DATA_NOTICE.md`; dispute packets and prompts are git-ignored. IndustryOR
  material is non-commercial only.
- **HiGHS prints `HighsMipSolverData::transformNewIntegerFeasibleSolution tmpSolver.run();`**
  on some MIPs (about 40 times in the test run). Harmless as far as the checks show:
  `docs/followup/RUN_NOTES.md`.
- `runs/` is git-ignored: commit a run directory with `git add -f`. The M6 dev runs
  (`runs/dev-1`, `dev-2-baseline`, `dev-perturbed-*`, `smoke`) and `logs/` are local only.
- `.env` is read only with `OPT_AGENT_LIVE=1`, so unsetting `ANTHROPIC_API_KEY` guarantees
  no spend. Paid runs happen in the owner's terminal (the sandbox breaks Python's TLS); give
  the commands and the `--plan` cost first.
- The LLM4OR data is in `data/external/` (git-ignored; `docs/EXTERNAL_DATA.md`), so CI's test
  job skips every test that needs data and copies `amendment_5` in `eval.json` forward. The
  `reproduce` job fetches all the data (LLM4OR's, and `python -m opt_agent.data`), rebuilds
  every number, then runs the whole suite with Pillow, where no test may skip.
- M6 rebuild order: `opt_agent.report`, then `scripts/amendment3.py`, then
  `scripts/eval_json.py`. CI checks the M6 freeze against its tag (`fetch-depth: 0`), so push
  tags with commits.

## Decisions made without the owner (session of 2026-11-15)
Logged here as the owner asked: the simplest reasonable option, where the request didn't say.
- **Step 0, the freeze checks.** `freeze.approval_at_tag` reads a study's approval and every
  file its fingerprint names from git's objects at the tag; M6's `tag_problems` and the new
  `followup_freeze.tag_problems` both use it (the LLM4OR data is git-ignored, so a local copy
  is checked against the tag's approval instead). `check()` still compares the working tree,
  because it gates a new test run, and it now refuses at HEAD for both studies. The rebuild
  runs the tag's code in a `git archive` tree (`opt_agent.frozen.Tree`) rather than HEAD's,
  so a later refactor can't silently change a number; `scripts/reproduce.py` started with the
  follow-up (3 files, byte for byte, about 5 s). Checked: with a throwaway edit under
  `src/opt_agent/` and fastapi/uvicorn added to the lock, the whole suite passed (988) and
  the follow-up rebuilt byte for byte; the edit was reverted.
- **Step 1, the demo** (`src/opt_agent/demo/`; FastAPI is imported only there, and it's the
  `demo` extra). fastapi 0.163.1 and uvicorn 0.54.0 (with starlette, click, annotated-doc)
  are pinned in `requirements.lock`, installed with the old lock as a constraint, so no study
  package moved; each tag keeps its own lock, which the rebuild checks.
  - **Modes.** Examples (default) replays the examples through `api.ReplayOnlyClient`, which
    has no key and sends nothing; other text gets 404. Live needs `OPT_AGENT_LIVE=1`; with it
    and no key the app refuses to start rather than quietly falling back. The examples
    replay for free in live mode too.
  - **Live guards.** One solve at a time (a second request gets 429, not a queue of paid
    calls); at most 4,000 characters (413); every reply capped at 8,000 tokens, half the
    studies' 16,000 (`api.max_tokens_cap`, a ContextVar read where requests are built, so
    the cap is in what's sent, hashed and cached; M6's longest formulation reply was 3,409
    tokens); and `budget.BudgetedClient` with a $0.50 cap by default
    (`OPT_AGENT_DEMO_CAP_USD`, ledger `logs/spend/demo.jsonl`). `api.UNFINISHED`'s cut-off
    message no longer names 16,000, since the demo's cap differs (the frozen code keeps its
    own message; `scripts/followup_results.py` matches the frozen one).
  - **Pipeline.** Self-correction (3 attempts, as evaluated), plus the report-only estimate
    and checklist and the explanation: up to 6 calls per problem.
  - **Examples.** Four original problems (paint production, café staffing, produce shipping,
    cattle feed), each with a hand-checked answer that a test re-derives with both solvers;
    only the staffing one is integer-sensitive (LP 15.4, integer 16). The page says whether
    a verified answer matches it, which is the point verification can't make on its own.
    Their replies go in `src/opt_agent/demo/replies/` (not `cache/`, which `.gitignore`
    ignores), written by `scripts/cache_examples.py` (paid; the owner runs it).
  - **Image.** `python:3.13-slim`, the whole lock (dev tools included: one lock is simpler
    than two), the package installed with its page and replies, a non-root user. CI's
    `demo-image` job builds it, smoke-tests `/health`, the examples and the paint example's
    replay (`scripts/demo_smoke.py`), and checks that live mode without a key won't start.
  - The sandbox can't bind or reach local ports, so the page was checked in the desktop
    app's browser pane with fake replies in a scratch directory (never committed).
  - **The examples' replies** (owner's terminal, 2026-11-15): 16 calls, $0.0139. Replayed
    with no key, all four are verified and equal their hand-checked answers, with no
    low-confidence or checklist flag; their models read the text correctly. So no example
    needed the silent-failure label the owner asked for in case one missed.
    `test_each_committed_example_replays_and_matches_its_hand_checked_answer` pins this.
- **Step 2, reproduce and the README.**
  - **`scripts/reproduce.py`** runs each study's frozen code in its tag's tree. It replays
    every committed answer from the run's cache through `scripts/replay_run.py` (a client
    that refuses every request; everything recorded must match except time and what was paid
    or cached), then rebuilds both M6 reports (the Amendment 3 row included), both follow-up
    files and both results files byte for byte. Locally: all 3,078 answers replay and all 6
    files match, in about 3.5 minutes. The M6 write-up scripts are copied in from HEAD,
    since they were written after the freeze against the same package.
  - **Linux versus macOS (CI, 2026-11-15).** On ubuntu-latest, M6 replayed and rebuilt
    exactly, but the follow-up didn't: for `industryor:29`, checklist revision, sample 1, CBC
    returned another optimal solution of the same model, so the checklist's rule 4 (a
    difference the optimum shows can't have changed the answer is a note) turned its flags
    into notes and no revision was made; the committed run (macOS) revised, to the same
    status and objective. And `stats.sign_flip_exact` gave four p-values that differ in their
    16th digit (floating-point sums), which changes the bytes of `followup_report.json` and
    `results/followup.json`, not any reported number. So the job runs on `macos-15`, the
    studies' platform; the frozen code can't be changed, and both differences are recorded
    here and in `scripts/reproduce.py`'s docstring.
  - **CI's `reproduce` job** fetches LLM4OR's data first (`scripts/fetch_llm4or.py`: a
    sparse clone at the pinned commit, every file checked against the hashes the studies
    recorded, never committed). Without the data there's no follow-up or Amendment 5 to
    check, so the script refuses rather than skipping.
  - **The README** was rewritten for a short read: pitch, screenshot, results, limitations,
    quickstart, reproduce, a diagram, positioning, links. The M6 write-up moved verbatim to
    `docs/EVALUATION.md` and the design sections to `docs/DESIGN.md`.
    `tests/test_readme_numbers.py` now checks the whole README (fenced code left out) against
    both results files, each results subsection against its own file, and
    `docs/EVALUATION.md` against `eval.json`.
  - **The screenshot.** No headless browser can start inside Claude Code's sandbox (macOS
    denies Chromium's Mach port registration), so `docs/demo.png` was captured in the
    desktop app's browser pane from the real demo (examples mode, the committed replies) and
    cropped. `scripts/screenshot.py` captures it headlessly (Playwright, the app in-process,
    no port), and CI's `pictures` job runs it and keeps a 2x PNG as the `demo-screenshot`
    artifact; either can replace the committed image.
  - Playwright and matplotlib are pinned in the optional `requirements-docs.lock` (owner's
    request, 2026-11-15), installed on top with requirements.lock as a constraint; neither
    freeze fingerprints it, and `tests/test_lock.py` checks it never re-pins a package of
    requirements.lock. The name says what it's for: requirements.lock already holds the
    `dev` extra (pytest, ruff, hypothesis). CI's `pictures` job (was `screenshot`) installs
    it from a fresh clone and runs both picture scripts. The demo page now renders the
    explanations' **bold** (DOM nodes only, no innerHTML).

## Decisions made without the owner (session of 2026-11-18, the polish list)
Logged as the owner asked: the simplest reasonable option, where the request didn't say.
- **Item 1, the static demo.**
  - **Computed at build time, not in the browser** (ADR-0008): a browser can't run CBC, so
    Pyodide would have dropped the CBC-versus-HiGHS cross-check. The build runs the demo app
    in-process (TestClient, examples mode, the committed replies) and saves the bytes of
    `/health`, `/examples` and each example's `/solve`; a test compares them with the app's
    answers. The page says plainly that the solving happened when the site was built.
  - **One page, two modes:** `page.html` says `data-site="server"`; the build switches it to
    `static` and stamps the commit (left out if tracked files have uncommitted changes).
    Static mode fetches relative paths (the site lives under `/opt-agent/`) and never posts;
    other text gets an examples-only refusal, as examples mode's 404 does. The app serves the
    page unchanged, so the local demo and `docs/demo.png` are unaffected.
  - **In `ci.yml`, not a separate workflow,** so the deploy waits for the tests:
    `static-demo` builds and checks the site on every push and pull request and uploads the
    Pages artifact; `deploy-pages` (needs `test` and `static-demo`) runs on `main` only, and
    only when the Pages API says the source is GitHub Actions, so CI stays green until the
    owner turns Pages on. `workflow_dispatch` was added so a deploy can be started by hand.
    `actions/upload-pages-artifact@v5` and `actions/deploy-pages@v5`, the current releases.
  - **The browser check** (`scripts/static_demo.py --check`, CI only: the sandbox can't start
    Chromium) loads the site under a base path with every request answered from the
    directory, as `scripts/screenshot.py` does: each example verified and matching its
    hand-checked answer, other text refused, no page error, and no request but GETs of the
    site's files. Locally the page was checked in the desktop app's browser pane, in both
    modes (a static server on the built site, and the app).
- **Item 2, the code tour.** The six follow one problem: `agent.py` (the map), `formulate.py`,
  `schema.py`, `solver.py`, `verify.py`, `self_correct.py`; `api.py`, `evaluate.py` and
  `scoring.py` are named after them as the evaluation's part, since the replay story is the
  evaluation's, not one problem's. The modules' code is unchanged, so both studies still
  rebuild byte for byte (`scripts/reproduce.py`).
- **Item 3, the README's fresh read.** Read as a recruiter (60 seconds: the title, the demo
  link, the pitch, the table, the screenshot) and as an engineer (10 minutes: results,
  limitations, how it works, reproduce). The top already worked; the edits are where text
  repeated itself or ran long: the pitch's long sentence split in two; NL4Opt's paragraph no
  longer restates the summary, and its dispute share leads with the count (6 of the 8 problems
  all three conditions got wrong), as the owner's wording rule asks, which also fixed the same
  share-first heading in `docs/EVALUATION.md`; H1's pre-registered reading said once;
  Limitations no longer repeats H2's caveats, and the integrality-rule bug joined the
  answer-key bullet; the demo, reproduce and development notes are shorter; the code tour is
  linked from "How it works" and "More detail". No claim or number was added or changed
  (`tests/test_readme_numbers.py`). The static page's note was shortened in the same pass (on a
  phone it ran to nine lines above the examples). Headings are unchanged: the static page links
  to `#try-the-demo`.

## Decisions made without the owner (session of 2026-11-19)
- **Item 1, the disagreement detector.** The unit is one single-shot answer that reported
  one, as for the number-coverage detector, so the two compare on the same 380 follow-up
  answers. "Same answer" is each grader's own code at its tag (`followup_report.same_answer`,
  1e-4; M6's status plus `ground_truth.same_value`, 1e-6), run inside the tag's tree; three
  samples agree only if every pair does, since a tolerance isn't transitive. NL4Opt has one
  sample and no checklist condition, so only (c) applies there and (d) is (c). For NL4Opt's
  "without the disputed problems", the analogue of the follow-up's 13 is the 5 main-run
  problems the same failure-type classification flagged. The real-signal rule (precision's
  lower 95% Wilson end above the base rate, with and without the disputes) was fixed before
  the run, knowing the intervals are too narrow, as a screen for a pre-registered study. After
  the run, only the results table's layout changed (the base rate's interval added, which the
  owner asked for); the counts are the one run's.
- **Item 4, the Agent Skill.** "Free listing" was first read as the free route the plugin
  docs describe, the repository's own marketplace file; the owner then said it meant a free
  listing on agensi.io, which they upload by hand (2026-11-19). For Agensi, the scripts got a
  shebang and the executable bit (its format asks for both; the skill's `name` already
  matches its folder). The repository's marketplace stays only while CI's `plugin` job
  (`claude plugin validate`, the CLI pinned at 2.1.311) passes; otherwise it and the README's
  install commands go. It passes, with no login, and the job also runs the README's two
  install commands against the checkout (`claude plugin marketplace add ./`, then `install`),
  so they're tested too. Validating `skills/opt-agent` alone fails by design: it has no
  manifest, the docs' single-skill layout, which the marketplace entry describes. The
  plugin's root is `skills/opt-agent/` itself (a plugin with `SKILL.md` at its root loads as
  one skill), so an install copies that folder, not the 80 MB repository; no `version`, so
  updates follow the commit. The helpers are a short, self-contained restatement of the
  project's checks (bounds, integrality, constraints, objective, the LP duality certificate,
  the explanation's number rule, the same regex and rounding as `explain.py`); they leave out
  the improving-ray check and the feasibility solve that settles CBC's infeasible or
  unbounded labels, so there a CBC-HiGHS disagreement is the only guard, and SKILL.md says to
  report no answer then. PuLP 4 only: the scripts stop with a clear message on PuLP 2. The
  `claude` CLI isn't on this machine, so `claude plugin validate .` wasn't run;
  `test_the_repository_is_a_marketplace_for_the_skill` checks the fields the docs require.
- **Item 2, the paid command.** One script, one `BudgetedClient`, one ledger
  (`logs/spend/paid-2026-11-19.jsonl`), for both parts. Part 1 uses single-shot (as M6) on
  dev only, so every formulation replays from M6's dev cache and only explanations are paid;
  it writes the rows to `runs/explain-dev/`, and Claude labels them afterwards from a sheet
  without the checker's flags (the protocol says how). Part 2 needs no change to the demo:
  each try has its own cache folder (an unsalted key, a fresh reply), so the chosen try's
  files replay in `src/opt_agent/demo/replies/` as they are; its first five samples per
  candidate are tried in order and the first that shows the loop is kept, every try recorded
  in `logs/demo-fix-step/tries.json` for the label. The traps (minutes against hours, grams
  against kilograms, 40% read as 40 vans) were chosen so that a literal misreading is
  infeasible, which is what sends Claude the conflicting constraints; whether Haiku falls
  into one is the run's question, and if no try does, nothing is chosen. The cap ($0.30) is
  about three times the expected cost: it binds only if replies run far longer than the
  demo examples' did.
- **Item 3, the labels.** Four Claude subagents labeled one batch each from sheets without
  the checker's flags (the protocol's blind step); three raised the same question about
  integer programs, settled for all four before scoring (`explanation_checker.md`, "Labeling
  decisions"). Three of the resulting false claims were re-solved with the project's solver
  and confirmed. Agreement between labelers wasn't measured. The run's cache was seeded with
  all of `runs/dev-1`'s cache, so it was pruned to what the run replays before committing
  (`scripts/explanation_checker.py prune`, which replays every explanation first).
- **The resampling study's build (after the owner's approval with three edits).**
  - **Units:** "verified" is read from the follow-up's own item records: a single-shot item
    holds only a confirmed answer, so a confirmed optimum (status "optimal") is verified. On
    the 121 problems, 359 of the follow-up's 363 single-shot answers were, so the expected
    units are 120 and the power was recomputed on those answers' rates (0.97 as seen, 0.46 if
    weaker; `docs/resampling/power.md`).
  - **Missing answers:** the unit is always a verified answer, so a missing answer anywhere
    differs from it and sets the flag with no special case; in R2's majority only verified
    answers vote, and a problem with no 3 agreeing ones has no majority answer (wrong).
  - **The same settings as the follow-up** are checked from the files, not assumed: for all 121
    problems the study's formulation and baseline requests have the follow-up's sample-0 cache
    keys (`resampling_freeze.requests_differ`, part of `unfinished()` and a test that runs
    where LLM4OR's data is, as in CI's reproduce job).
  - **The runner** has its own six cells rather than `evaluate.py`'s full cross of conditions
    and samples, but each call goes through `evaluate.run_item`, the follow-up's per-item
    code; Amendment 1 is a cell's fourth errored line, after which it isn't retried and the
    analysis reads it as no answer. `followup.read_sealed`/`read_test` are the follow-up's
    readers without its gate, used only behind `resampling_freeze.check()`.
  - **The freeze** was written by Claude because the owner asked for it in chat (the approval
    records that in `approved_by`); it covers every source file, so the tag's parent is the
    approved commit and the tag is the commit that adds `FREEZE.json`, as for the follow-up.
    CLAUDE.md and this file aren't fingerprinted, so updating them keeps the freeze matching.
  - **The freeze commit's own CI run failed** (`4c2105e`, the tag's commit): the coverage
    check, since the new modules' command lines and status paths had no tests and the total
    fell more than a point under the README's badge. Tests added in `a66ec07` (no change to
    any frozen input) brought it back within the point, and CI passes from there on. Nothing
    about the frozen inputs was wrong; `python -m opt_agent.resampling_freeze` verifies the tag.

## Decisions made without the owner (session of 2026-11-22, the portfolio pass)
- **The first screen's visual is `docs/headline.png`.** It's the one existing picture that fits
  a laptop screen with the three headline bullets under it (2100x560); the demo screenshot
  (1950x2210) would push them off it, so it stays below. The link keeps "Try the demo in your
  browser", not "live demo": in this README, live mode means paid calls, which the static page
  never makes (Limitations).
- **No screenshot of the disagreement badge.** The sandbox can't launch Chromium (its Mach
  port check-in is denied), and `scripts/screenshot.py`'s frame ends above the Flags card, so
  the owner would run a capture with a frame that includes it, in their terminal.
- **The third headline bullet** says "Exploratory", "blind labels" (Claude's, an LLM's, not a
  person's) and "development problems only", as CLAUDE.md's rules ask; its 22 → 11 of all 88
  keeps the owner's headline whole and gives the `EXPLORATORY` check its four numbers.
- **Two lines outside the first screen changed:** "More detail" no longer calls the resampling
  study "not yet run" (its pre-registration is linked in the bullet above it), and the Results
  intro says where the exploratory bullets' numbers come from.
- **Links:** every README link and every link the static demo makes (its saved responses, the
  commit, the analysis, `#try-the-demo`) returned 200 over public HTTP, anchors included.

## Decisions made without the owner (2026-11-22, the second-model study)
- **The pair is Haiku's sample 0**, chosen as the first sample (the plain request, as Sonnet's
  one sample is), knowing it's Haiku's lowest-scoring sample on these problems (95 of 121
  right; samples 1 and 2: 102 and 101). That favors Sonnet by about 3.6 points against Haiku's
  average, so the pre-registration says so and adds sensitivity rows against samples 1 and 2
  (no claim). A per-problem random sample or Haiku's majority of three were the alternatives:
  the first is harder to explain and was just as known in advance, the second asks a different
  question (one Sonnet sample against three Haiku samples).
- **The verdicts follow the follow-up's convention:** supported or not supported only on a
  detected difference (p < 0.05, either way); otherwise inconclusive, with the interval and the
  follow-up's "no difference larger than X points" rule, never "no difference"; and
  "incomplete" (no verdict) if the cost guard stops the run. No equivalence margin was added.
- **The checkpoint continues on its own** when the projection is at most $7.00 ("pauses and
  projects" read as a check inside the run, not a prompt); it records its numbers in
  `results.jsonl` either way. Its projection is the mean cost of the answered problems among
  the first 10 in the follow-up's run order, times 121. On Haiku's costs those 10 (all
  ComplexLP) project 0.78 of the real total, so the pre-registration calls the checkpoint a
  noisy early stop and the hard cap the guarantee.
- **Matching Haiku's run, checked rather than assumed:** the requests byte for byte against the
  cached ones, and a replay of Haiku's 121 sample-0 answers through the new code (every field
  back, the reason text included). The code changes since `followup-freeze` are listed as a
  declared difference anyway. No `fallbacks` parameter: a fallback model would answer some
  problems, so a refusal stays a reply with no answer.
- **CI and the tag:** the code commit and the freeze commit (`docs/second_model/FREEZE.json`,
  whose parent is the approved commit) were pushed together, CI ran on the freeze commit with no
  tag yet, and the tag was created after CI passed (the owner's order). So no test may need the
  tag: `test_the_tag_if_it_exists_holds_exactly_the_approval` checks it only once it exists, and
  the fake-run rebuild test uses the tag's tree when there is one and HEAD's before.
- **reproduce.py replays a run its cost guard stopped** up to where it stopped
  (`second_model.run(..., limit=)`); a call still errored after Amendment 1's passes has no
  cached reply, so a replay of such a run would stop there and need handling then.

## Decisions made without the owner (2026-11-22, the second-model study's Amendment 1)
- **The amendment is a section appended to the pre-registration** (the owner's instruction),
  and the text the first tag froze is byte for byte the start of the file (a test checks it).
  The amended approval is a new file, `docs/second_model/FREEZE-2.json`, so the first
  (`FREEZE.json`) stays as committed and its tag keeps verifying; only the new tag gates the
  run.
- **Stage 1's checkpoint compares with its new cap,** $11.00: the frozen rule was "stop if the
  projection is over the cap", and the cap is what changed.
- **Stage 2's checkpoint projects the total:** stage 1's actual cost (its items' `cost_usd`)
  plus stage 2's mean so far times 121, against $13.50, so both stages' guard reads one way.
- **Stage 2's analysis runs only when it settled all 121 problems;** otherwise it's
  "incomplete" (or "not started" if stage 1 wasn't complete), with what it reached and cost,
  and no partial test. Haiku's single-shot-against-no-solver context is reported either way.
- **The replay check maps one rewording:** four of Haiku's no-solver answers were cut off, and
  their recorded reason says "at 16000 tokens" where the current message says "at its
  max_tokens limit" (`second_model_freeze.REWORDED`). Every other field replays as recorded.
- **The run is one command for both stages:** stage 2 starts on its own once stage 1 has
  settled every problem, and the command exits before stage 2 if a stage-1 call still has
  resume passes left (running it again retries that call).

## Decisions made without the owner (2026-11-22, the second-model study's analysis)
- **The write-up is in `docs/second_model/`,** not `docs/second-model/` as the request said:
  the pre-registration names `docs/second_model/DEVIATIONS.md` (section 7), and both freezes
  and the power analysis already live there.
- **RESULTS.md is rendered, DEVIATIONS.md is written.** As for the resampling study, a script
  (`scripts/second_model_results.py`) lays out `results/second_model.json`'s values in the
  owner's order (the pre-registered result, the sensitivity rows, the secondary results, stage
  2, cost, the deviations, the limitations), so every number in it is the report's and a test
  checks it; the deviations and the counts the frozen analysis doesn't make are written by hand
  from the run's records, with the command that counts them. `scripts/reproduce.py` is
  unchanged: it rebuilds the JSON byte for byte, and a test checks RESULTS.md against the JSON.
- **Two deviations, both found by checking the report against the pre-registration:** stage
  2's cut-off replies (planned through Amendment 1, not computed by the frozen analysis), and
  Sonnet's p90 latency in the README's cost table, checked against `results/headline.json`
  rather than `results/second_model.json` as section 7 says. The p90 was kept so Sonnet's rows
  read like Haiku's; dropping it would remove the deviation.
- **The README test reads a difference in points:** `results/second_model.json` stores each
  paired difference as a share, so the test counts each `difference` and `difference_ci95` value
  times 100 too (no other results file has those keys), and it skips stage, deviation and
  "samples 1 and 2" numbers and the hypothesis name S1, as it skipped R1 and H1.
- **No spin, as asked:** the verdict is stated as the rule gives it (inconclusive), with the
  interval and the pre-registered "no difference larger than X points" reading; the
  sensitivity rows are labeled "no claim" whatever their p-values, and the README doesn't call
  either model better (the numbers: `results/second_model.json`).

## Decisions made without the owner (2026-11-23, the p90 and the post hoc count)
- **Sonnet's p90 is gone from `results/headline.json` too,** not only from the README:
  `scripts/headline.py` computes no p90 for Sonnet's rows (`WITHOUT_P90`), so the record holds
  only what its report has, and a README test checks Sonnet's two rows against
  `results/second_model.json` directly. The two cells show a dash and the caption says why; the
  other rows and the figure are unchanged byte for byte.
- **The post hoc count has its own record,** `docs/second_model/no_answer.json`, written by
  `scripts/second_model_results.py` from `runs/second-model/results.jsonl` (the latest stage-2
  item per problem; a reply of a kind other than the two it counts stops it), so the README
  number test can check RESULTS.md's post hoc sentence, and a test recounts it from the
  committed run. Its right-answer counts are the frozen report's; `results/second_model.json`
  is untouched. The README doesn't repeat the sentence (the owner asked for it in RESULTS.md).

## Decisions made without the owner (2026-11-23, the second-model samples study)
- **Its own name and files, next to the second-model study's:** S2 (the README test already
  skips S1 and S2 as names), `docs/second_model/SAMPLES_PREREGISTRATION.md` and
  `SAMPLES_FREEZE.json` (the owner asked for `docs/second_model/`), three new modules, and
  `runs/second-model-samples` and `results/second_model_samples.json`. No existing module under
  `src/opt_agent/` changed, so the pipeline is `second-model-freeze-2`'s (a test checks it at
  the tag).
- **"Exactly as Haiku's samples 1 and 2" means:** the same request as sample 0 (no field names
  a sample), one session per sample with the cache key salted by the sample, one pass,
  problem by problem, as `evaluate.evaluate` ran them. The gate checks each request against the
  one the second-model run sent for Sonnet's sample 0 and against Haiku's sample-1 and
  sample-2 requests in the follow-up's cache.
- **The primary method is the follow-up's own function,** `followup_report.contrast` (Haiku as
  "a", Sonnet as "b"), so it's its sign-flip test, bootstrap and majority McNemar, not a copy;
  the verdict rule mirrors S1's (supported, not supported, inconclusive, incomplete), on the
  sign-flip p and the sign of the mean-score difference. Silent failures add up
  `second_model_report.failures` over the three samples, so each sample is counted as before.
- **The checkpoint counts calls, not problems:** after the first 10 problems (20 calls) it
  projects their mean cost times 242. A replay's limit counts calls too, since the cap can stop
  the run between a problem's two samples.
- **What was known is in the pre-registration, and a test checks it** against
  `results/second_model.json` and, with the data, against the two records (Haiku's 298 of 363,
  its per-problem counts, and the 211 of 242 Sonnet's new samples would need for a higher mean
  score). No power analysis: section 5 cites the follow-up's `power.md` for scale only.
- **The code commit and the freeze commit were pushed together,** as for Amendment 1: the
  fake-run reproduce test needs the freeze committed and skips before it, and CI's reproduce job
  fails on any skip. The tag went on the freeze commit only after CI passed on it.
- **The first freeze commit (`5c87eb4`, on `276b52a`) was superseded before anything was pushed
  or tagged.** Run once that freeze was committed, the fake-run reproduce test found that the
  report recorded the run directory's path, so a rebuild from a copy of the run in the tag's
  tree couldn't come out byte for byte. The fix (the report records no run path, and a test
  moves a run to check it) changed the analysis, so the study was approved again on the fixed
  commit, and the tag is on that second freeze commit. History isn't rewritten: both freeze
  commits are in it, and only the tagged one counts.

## Decisions made without the owner (2026-11-29, the samples study's analysis)
- **The write-up mirrors the second-model study's:** `docs/second_model/SAMPLES_RESULTS.md` is
  rendered from `results/second_model_samples.json` by `scripts/second_model_samples_results.py`
  (which reuses `scripts/second_model_results.py`'s formatting, so both show numbers alike),
  and `docs/second_model/SAMPLES_DEVIATIONS.md` is written by hand from the run's records, with
  the command that counts what the report doesn't. Tests: the rendering is current, and the
  committed verdict, p-value, interval and majority counts follow from the report's own
  per-problem scores (`tests/test_second_model_samples_results.py`); every number in the
  write-up and in the README's new subsection is checked against the JSON
  (`tests/test_readme_numbers.py`).
- **One deviation, found by reading the pre-registration against the report:** section 3's
  declared difference 3 says output tokens are reported for each model, and the frozen
  analysis reports them only for Sonnet's new samples (as that sentence's parenthesis scopes
  it). The other samples' counts are in the deviations file, from the run records; no number
  in the report changes. Nothing else ran differently: the run was one pass at the tag, the
  same evening as the freeze, every stored request byte for byte the frozen one, in the planned
  order, with no error, retry or resume.
- **The README:** a "Three samples each" Results subsection, checked against the new results
  file; the "One model" limitation now gives both comparisons; the Results intro, the
  reproduce section's tag list and "More detail" name the fifth study. On the first screen only
  the paragraph under the bullets changed (the owner's request): "five studies", and the
  larger-model question with its plain answer, no number. The bullets, the figure, the
  accuracy table and the cost table are unchanged.
- **The per-problem mean score on a 0 to 3 scale** (the owner's reply format) isn't in the
  report, which stores each model's mean score as a share of its answers; the reply gave it as
  the report's share times 3, and the write-up and README keep the share, which the tests can
  check.

## Decisions made without the owner (2026-11-30, the first screen's third bullet)
- **The cost per correct answer is the three-sample figure,** as the owner asked if the
  records support one, and they do: each model's samples 0 to 2 on the 121 problems are in
  the committed logs, every answer one call with its cost. The owner's draft said "about 10x",
  which is sample 0's ratio (`results/second_model.json`'s cost per right answer); the
  three-sample ratio is higher (`results/headline.json`, `models`). The README gives it to one
  decimal, since the number test reads a whole number as exact: rounded to a whole "x" it would
  match nothing, and the record shouldn't store a rounded ratio to make it pass.
- **"20x Haiku's token price"** holds for input and output tokens alike at prompts up to
  100,000 tokens (above that, Haiku's price rises); no prompt here came near that. The record
  takes the ratio from `pricing.PRICES`' normal rows and refuses an answer whose logged cost
  isn't its tokens at those prices, so it's the price every one of these answers paid.
- **The record:** `scripts/headline.py` adds `models` to `results/headline.json`; the figure's
  numbers and the cost table's are unchanged, and the JSON was written without redrawing
  `docs/headline.png`. Of the six sample totals, four are checked against the results files
  that report them (Sonnet's three; Haiku's sample 0, in `results/second_model.json`); Haiku's
  samples 1 and 2 over these 121 problems are only in its log, whose 128-problem totals the cost
  table already checks against `results/followup.json`.
- **The wording** is the owner's draft with a bold lead like the other two bullets ("A larger
  model did worse."), Claude Haiku 5.5's full name at its first mention, "against" (the
  README's word; it never says "vs"), and "p = 0.004" as the owner wrote it (the Results
  subsection gives the same p to two significant digits).
- **Where 21 → 10 went:** a new last Results subsection, "Explanations (exploratory)", with the
  bullet word for word, so its `EXPLORATORY` check is unchanged; a new test keeps it between
  "## Results" and "## Limitations". The Limitations bullet on the explanation checker still
  gives it too, as before. The Results intro now says the first screen's token price and cost
  per correct answer come from `results/headline.json`.
- **The fit check** used the method of 2026-11-22 (a preview, since the page isn't pushed yet:
  GitHub's markdown API, GitHub's README styles, a 924 px box, at 1440x900), with the badges
  as 20 px placeholders so that no request carried the repository's path to a third party.
  Then, on the live page at 1440x900 (the old README), a hidden copy of the third list item
  holding the new text measured its height at GitHub's own width, and was removed: 3 lines,
  the same as the old bullet's.
- **CLAUDE.md** was updated too, though not asked: its hard rule described the old third
  bullet's check, and "where things stand" pointed to open item 22.

## Decisions made without the owner (2026-12-07, the plugin directory)
- **The plugin's root stays `skills/opt-agent/`,** with `SKILL.md` at its root: Claude Code
  loads "a plugin with SKILL.md at its root, no skills/, and no skills key" as one skill, and
  the validator lists it (`skills: opt-agent:opt-agent`) with the manifest present. So the
  Agensi upload, the README's install commands and the marketplace entry don't change; the
  folder gains `.claude-plugin/plugin.json`, `README.md` and `LICENSE`.
- **`"version": "1.0.0"`,** reversing 2026-11-19's "no version, so updates follow the commit".
  Without one, Claude Code's version for a GitHub source is the commit SHA, so every commit to
  this repository (docs included) would be a new version, and the directory scans every
  commit, with a reviewer publishing each version by default. With one, users update only when
  it's raised, so `test_a_changed_skill_gets_a_new_version` fails when any file in the folder
  changes, until plugin.json's version is raised and `RELEASED` set to the new version and the
  digest the failure prints.
- **The README** says what the plugin runs, writes, sends and fetches (the checklist asks for
  all of it): the two scripts, PuLP's temporary files for CBC (written to the temp folder and
  deleted after each solve, `pulp/apis/coin.py`), no network, and the one `pip install`. It
  restates no number; it points to the README's results, as `SKILL.md` does. The install line
  is the one the validator suggests (`/plugin install opt-agent --marketplace
  Max25R/opt-agent`, Claude Code 2.1.275 or later).
- **`LICENSE` is a copy of the root one,** byte for byte (a test checks): an install copies only
  the folder, and MIT asks that its notice go with every copy. plugin.json also says `MIT`.
- **The marketplace entry is unchanged** (strict by default, so plugin.json and the entry
  merge); a test keeps the fields both set (description, license, repository, homepage,
  keywords) equal. No author email in plugin.json: the portal asks for a contact email itself.
- **CI's plugin job** pins Claude Code 2.1.334 instead of 2.1.311 (the version tested here,
  which has `--profile directory`; whether 2.1.311 has it wasn't checked) and adds `claude
  plugin validate --profile directory ./skills/opt-agent`, without `--strict`, so the icon
  warning doesn't fail it. The job's whole sequence passed locally in a throwaway config
  folder.
- **The whole repository against the directory's limits** (HEAD's tree, 2026-12-07): 23.8 MiB
  archived (limit 50), 109.5 MiB unpacked (limit 256), 4,638 files and folders (limit 10,000);
  no names invalid on Windows, no `.gitattributes`, no links or submodules. `runs/` is 102.5 MiB
  of the unpacked size, so committed runs are what would reach a limit.
