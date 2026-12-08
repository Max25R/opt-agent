# opt-agent

An Agent Skill for optimization word problems: how much of each thing to make, buy, ship,
hire or schedule to maximize or minimize something under limits. Claude writes the problem
as a linear or integer program, solves it with CBC, solves it again with HiGHS, checks CBC's
answer by plain arithmetic, and explains a verified answer using only the solver's numbers.
The workflow is in [`SKILL.md`](SKILL.md).

It comes from [opt-agent](https://github.com/Max25R/opt-agent), a project that evaluates this
pipeline on public benchmarks. "Verified" means the answer is right for Claude's model, not
that the model says what the problem says: in the project's evaluation most wrong answers
passed every check ([results](https://github.com/Max25R/opt-agent#results)). So the skill
shows the model with the answer and asks you to check it against the text.

Install it from the project's repository, which is also a plugin marketplace (Claude Code
2.1.275 or later):

```
/plugin install opt-agent --marketplace Max25R/opt-agent
```

## What it runs, sends and fetches

- **Runs:** two Python scripts in `scripts/`, on your machine, when Claude follows the skill.
  `solve_and_check.py` reads a model (JSON) from a file or standard input, solves it with CBC
  through PuLP and with HiGHS through SciPy, checks CBC's answer (bounds, integrality, every
  constraint, the objective, and for a linear program a duality certificate), and prints a
  JSON report. `check_explanation.py` reads that report, the model, an explanation and the
  problem text, and prints every number in the explanation that nothing backs.
- **Writes:** only to standard output, apart from the files PuLP passes to CBC, which runs as
  a separate local process: a temporary model and solution file in your system's temp folder,
  deleted after each solve.
- **Sends and fetches:** nothing. No network calls, no API key, no telemetry.
- **Needs:** Python 3 with PuLP 4 (with CBC) and SciPy: `pip install "pulp[cbc]" scipy`, the
  only download involved (from PyPI), done once by you or by Claude with your permission. On
  Apple Silicon, pin `cbcbox==2.929`: later builds crash there. The project tests the scripts
  with PuLP 4.0.1, cbcbox 2.929 and SciPy 1.18.1.

## License

MIT, in [`LICENSE`](LICENSE), a copy of the project's own: an install copies only this
folder, and the license asks that its notice travel with every copy.
