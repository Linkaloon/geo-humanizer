# geo-humanizer

Clean up AI-assisted geological writing without changing what it claims.

Give it a geology paragraph and it comes back clearer, with observation kept apart from interpretation, terminology used consistently, and every claim's certainty and scope intact. It will not touch a number, a unit, an interval, a grade, a coordinate, a sample or hole ID, a mineral or rock name, or a citation. Where a better sentence would need a fact the text does not supply, it flags the gap instead of filling it.

Version 0.4.0. One file, `SKILL.md`, in plain English. No code and no dependencies.

## What it does to a paragraph

**Before.** Hole EX-24-012 intersected spectacular potassic alteration with abundant chalcopyrite from 40 to 210 m downhole. The Company interprets this zone as potentially representing the main feeder structure of a porphyry system.

**After.** Hole EX-24-012 intersected potassic alteration with abundant chalcopyrite from 40 to 210 m downhole. This zone is interpreted to potentially represent the main feeder structure of a porphyry system.

It cut "spectacular", which carried no checkable fact. It moved the interpretation out of the company's name, because a company is not a person and cannot interpret anything. It left "intersected" alone, because nothing was wrong with it. It left the depths, the minerals, the hole ID and the hedge "potentially" exactly as written. Then it flagged that the text states no basis for the feeder interpretation.

More cases, including the ones where it refuses to edit at all, are in [examples/before-after.md](examples/before-after.md).

## Install

For Claude Code:

```
git clone https://github.com/Linkaloon/geo-humanizer ~/.claude/skills/geo-humanizer
```

Start a new session, then invoke it with `/geo-humanizer` or just ask it to clean up a paragraph.

For any other agent: `SKILL.md` is plain Markdown with a YAML frontmatter block. Nothing in it is specific to one tool. Paste the body in as a system prompt, or point your harness at the file.

## Use

Paste in the text and say what it is for. The skill asks if the audience is unclear.

It handles four audience modes, which change the form and how much it is allowed to define:

| Mode | Form |
|---|---|
| News-release geology paragraph | One to three short paragraphs, headline observation first |
| Technical report geology chapter | Descriptive or process narrative as supplied, figures cited throughout |
| Conference abstract or paper | Tight, observation-heavy |
| Investor presentation | Lead-sentence bullets, one idea each |

If you supply a sample of your own writing, it reads it and matches your rhythm and conventions. With or without one, a sentence with nothing wrong stays word for word.

### Audit without rewriting

Ask it to audit, scan, or flag the text and it lists the problems and changes nothing. That suits a chapter or a draft that is someone else's to edit. Each entry quotes the words, names the problem, and gives a short fix, with claim problems first and wording second. It gives no score and never guesses whether AI wrote the text.

## What you get back

Seven sections, in this order:

1. **Cleaned text**, with routine edits applied and nothing else in it.
2. **Status line**, only when a proposal is pending, so you never mistake a draft for a finished one.
3. **Proposed changes for approval**, numbered, each with the quoted span and the reason. None of these are applied to the cleaned text. You decide.
4. **Gaps flagged**, ordered by what matters most to technical clarity: missing bases, missing depths and orientations, ambiguous references, and any conflict between your text and the supporting material you gave it.
5. **Optional definitions**, only where it is certain of a standard general meaning, and never for a regulatory term.
6. **Change log**, one plain line per kind of edit actually made.
7. **Fidelity line**, confirming it compared your text and the cleaned text word by word.

The split between 1 and 3 is the point of the whole thing. Wording changes get applied. Anything that touches a claim gets proposed and waits for you. There is one exception, company judgments, and one setting that turns it off.

## The one setting

`judgment-conversion`, at the top of the Professional judgment section. It governs the one edit in the skill that people argue about.

Where your text credits a company with a geological judgment, "the Company interprets the breccia as a diatreme", the skill rewrites it in the passive, "the breccia is interpreted to be a diatreme", and logs the edit. A company is not a person. It can drill, plan, report, and take a business or legal position, and the skill leaves all of those alone. It cannot interpret, estimate, or conclude anything geological. Only people exercise professional judgment.

Some users would rather approve that change each time, because it alters who the text says holds a claim. The `propose` setting is for them.

```
judgment-conversion: apply     # the shipped default, rewrite it and log the edit
judgment-conversion: propose   # leave it, and propose the change for approval
```

Edit that line if you disagree, or override it for one piece of text when you invoke the skill. Note what the conversion does and does not do: it removes the stated holder of the judgment, and it does not satisfy any requirement to identify who is responsible for it.

## Make it yours

The House style section and hard rule 7 carry one set of conventions, Canadian spelling among them, and they are the shipped default rather than a standard. Edit them to match your own house style, your journal's, or your employer's.

What is worth leaving alone is everything above House style: the governing principle, the hard rules on numbers and names, and the Source fidelity rules. Those are what keep an edit from quietly changing a claim.

## What it does not do

- **It does not check disclosure compliance.** It edits wording. It does not assess whether anything meets NI 43-101, JORC, the CIM standards, or any other reporting standard.
- **It is not for evading AI-use disclosure or AI-authorship detection.** It makes writing clearer and more accurate, not harder to attribute. Where a journal, an employer, or a regulator requires you to disclose AI assistance, that obligation stands.
- **It does not take responsibility for the result.** You do, and where one is required, the qualified person does. Check the cleaned text against your source before you use it.
- **It does not fill gaps.** If the geology needs a fact the text does not have, you will get a flag, not a sentence.

Every hole ID, grade, interval, project and company name in `SKILL.md` and in the examples is invented. None of it describes a real property, drill programme or issuer.

## How it was built

The [harness](harness/) ships with this repo: 63 cases, 343 assertions, and the two scoring prompts. Every name in it is invented. Run it against your own model, because a pass on one model is not a pass on another.

Developed across five evaluation rounds, from 0.1.0 to 0.2.4. Each round ran the skill over a set of geology cases, scored the output against the rules, and fed the failures back into the wording. Most of the Source fidelity section exists because an earlier version got something wrong. Versions 0.2.5 and 0.3.0 were narrow fixes made after that programme. 0.3.1 was evaluated again on the judgment-conversion cases, and shipped with `propose` as the default. 0.4.0 makes `apply` the default, adds audit-only mode, and adds the rules on good sentences, generic sentences, reader-steering, and colon reveals.

## Attribution

The method and the six-layer structure are adapted from [academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer), Copyright (c) 2026 AIScientists-Dev, MIT per its LICENSE file. That work builds on [blader/humanizer](https://github.com/blader/humanizer) (MIT) and adopts standards from [koaeraser/ARMS](https://github.com/koaeraser/ARMS).

**What carries over:** the audit-then-rewrite process, the six-layer scheme, and the general AI-tell catalogue in Layer 1.

**What is original here:** the geology tells in Layer 2, the source-fidelity rules, the observation-versus-interpretation discipline, the professional-judgment rule and its setting, the audience modes, the worked examples, and the evaluation programme. No wording was copied from the upstream files.

**Ideas from elsewhere:** leaving good sentences alone, testing whether a sentence could describe anyone's project, reader-steering, colon reveals, and audit-only mode draw on [no-ai-slop](https://github.com/petergyang/no-ai-slop) by Peter Yang (MIT). The rules were written independently for geological editing.

See [NOTICE](NOTICE) for the full chain.

## License

MIT. Copyright (c) 2026 Jeremy Link. See [LICENSE](LICENSE).

## Files

```
SKILL.md                     the skill
examples/before-after.md     worked cases, including the refusals
harness/                     63 eval cases and the scoring prompts, so the
                             claims above are checkable rather than trusted
README.md                    this file
NOTICE                       attribution chain
LICENSE                      MIT
```
