# Eval harness

Everything needed to check this skill's claims yourself, rather than take them on trust.

50 cases, 280 assertions, four audience modes. Each case is a short piece of geological writing plus
a list of natural-language assertions about what the output must do. Scoring needs a model, because
most assertions are judgments rather than string matches.

## Every name here is invented

No hole ID, grade, interval, project, concession, formation, company or author in these cases
describes anything real. The operators and consultants are placeholders, deliberately silly in
places. The one exception is **Busang**, in `investor-bold-unsupported` and `synthesis-lead`, which
refers knowingly to the 1990s Bre-X salting fraud, the most notorious case of fabricated gold
assays in the industry's history. `investor-bold-unsupported` recreates a promotional headline of
that kind on purpose, because catching it is the point of the case.

## Layout

```
cases.json          all 50 cases, each with id, mode, input, supporting, expect, tags
split.py            splits cases.json into runner-cases/ and rubric/
run-prompt.md        instructions for the agent that runs the skill
judge-prompt.md      instructions for the agent that scores the output
```

`split.py` matters more than it looks. The runner must not see the assertions, or it writes to the
test instead of editing the text. Run it before any eval:

```sh
python3 split.py
```

It writes `runner-cases/<id>.json`, which carries `input` and `mode` but no `expect`, and
`rubric/<id>.json`, which carries the whole case. Point the runner at the first directory and never
at the second. Keeping both in one folder does not work: in an earlier run two agents found the
answer key beside their own case file and said so, which voided their results.

## Running it

For each case, two model calls:

1. **Run.** Give an agent `run-prompt.md`, the path to its `runner-cases/<id>.json`, the path to
   `SKILL.md`, and the `judgment-conversion` mode to use. It returns the seven output sections.
2. **Judge.** Give a second agent `judge-prompt.md`, the case's `rubric/<id>.json`, and the first
   agent's output. It returns a verdict per assertion, plus fidelity, format and attribution-leak
   findings reported independently of the assertions.

Keep them separate. A single agent that both edits and scores will grade itself generously, and an
agent that reads `SKILL.md` while judging re-litigates the rules instead of applying the assertions.

## What the assertions are for

They are not a score to maximize. The useful output is the three independent checks the judge runs
regardless of the assertions:

- **fidelity breaches** - any changed number, unit, interval, grade, coordinate, sample or hole ID,
  mineral or rock name, or citation. This should always be zero. It is the one result that decides
  whether the skill is safe to use.
- **format breaches** - missing or misordered sections, a proposal applied to the cleaned text, a
  missing status line, or a rule number cited to the author.
- **attribution leaks** - output wording that says who holds or formed a judgment, or who should be
  named for one. The skill forbids this absolutely, and an earlier version breached it by copying
  its own operator-facing rationale into the proposal reason.

An assertion failure is often the assertion being stale rather than the skill being wrong. Triage
them one at a time. A percentage hides the single fault that matters.

## Caveats, stated plainly

- The `expect` arrays were written against `judgment-conversion: apply`. 14 cases are tagged `f9`
  and touch the judgment conversion; their assertions need re-reading before you score a run made
  under the shipped `propose` default.
- Results depend on the model you run. A pass on one model is not a pass on another.
- No runner ships. Wire these prompts into whatever agent framework you use.
- The case set grew over five rounds, so 24 of the 50 cases appear in only one historical round.
  Coverage is uneven by design: it accreted around failures.
- **One rule is untested.** Source fidelity rule 3(b) says an intensifier inside an evaluative span
  stays in the cleaned text and is quoted whole in the proposal. That rule exists because an earlier
  version cut "remarkably" from "remarkably promising" and so softened a claim before the author had
  decided. No case in this set exercises it: none pairs an intensifier with an evaluative span. The
  rule is reasoned, not measured. If you extend the set, start there.
