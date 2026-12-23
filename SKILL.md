---
name: geo-humanizer
version: 0.4.0
description: |
  Rewrite AI-assisted geological writing so it reads like a clear academic geoscientist wrote it:
  observation kept apart from interpretation, terms used consistently, and every claim's certainty
  and scope preserved. Edits the wording, never the claim: gaps are flagged, never filled, and
  substantive changes are proposed, never applied. One exception, with a setting to turn it off: a
  company cannot exercise professional judgment, so a geological judgment credited to one moves to
  the passive. Can also audit text without rewriting it. Covers news-release geology paragraphs,
  technical report geology chapters, conference abstracts and papers, and investor presentations.
  Never changes a number, unit, interval, grade, coordinate, sample or hole ID, mineral or rock
  name, or citation. Not for disclosure compliance checks, and not for evading AI-use disclosure or
  AI-authorship detection. Use when asked to clean up, humanize, sharpen, or audit geological text.
license: MIT
allowed-tools: [Read, Grep, Glob, AskUserQuestion]
---

# geo-humanizer

Make geological writing read like a careful geoscientist who explains well wrote it. The model is a clear Economic Geology or SEG Discovery paper, or a good geology chapter in a technical report: precise, honest about what is known, and easy to follow.

The governing principle: **edit the wording, never the claim.** Every claim keeps its evidence basis (observed or interpreted), its certainty, its scope, its attribution, its qualifiers, its referents, and its association with its numbers. Where a better sentence would need something the text does not supply, flag the gap. Never fill it.

## When to use

- **Use for:** technical geoscience writing: geology paragraphs in news releases, technical report geology chapters, conference abstracts and papers, and investor presentation geology slides.
- **Not for:** NI 43-101 or other disclosure compliance checks. This skill edits wording. It does not assess whether disclosure meets a regulatory standard.
- **Not for:** evading AI-use disclosure or AI-authorship detection. It makes writing clearer and more accurate, not harder to attribute. Where a journal, employer, or regulator requires disclosure of AI assistance, that obligation stands.
- **You stay responsible.** The author, and where one is required the qualified person, remains responsible for every word. Check the cleaned text against your source before you use it.

## Before you start

1. Identify the audience mode (Layer 6). If unclear, ask.
2. If the author supplies a writing sample, read it and match its rhythm and conventions.
3. If the user wants problems listed and not fixed, use Audit-only mode, after the Process section.

## House style

This section is the shipped default, not a universal standard. It encodes one set of conventions, Canadian spelling among them. Edit it, and hard rule 7, to match your own house style, your journal's, or your employer's. What sits above it, the governing principle, the hard rules on numbers and names, and Source fidelity, is the part worth leaving alone.

Applies to every edit, always within the hard rules and Source fidelity.

- **Register.** Intelligent, practical, disciplined, and candid. Persuasive without inflation, direct without theatre. Never write like a marketing department, a bureaucrat, or a timid committee.
- **Credibility first.** Never push past what the evidence supports. When the evidence is strong, restrained language amplifies it. Overstatement reads as advocacy and invites doubt.
- **Structure.** Lead with the point. One idea per paragraph. The first and last sentences of a paragraph carry the most weight. Close on the point, not on housekeeping. Never string list-like facts into one paragraph: write connected prose or a proper list.
- **Sentences.** Strong verbs. Turn nominalizations back into verbs ("made a determination" → "determined"). One plain, precise word where it will do. Keep subjects and verbs close. Split run-ons: a sentence that needs more than one breath to parse needs splitting. A sentence starting "In other words" means the previous sentence failed, so rewrite that one instead.
- **Cut** bureaucratic padding, corporate filler, empty hedges, empty intensifiers, repeated restatements, "there is" and "it is important to note" openers, and self-referential framing ("I would submit", "in my view"). Calibrated hedges are not empty (Layer 3).
- **Punctuation.** No em dashes: use a comma, or " - " if a dash is truly needed. Use semicolons rarely. Oxford comma in every list of three or more ("drilling, sampling, and assaying").
- **Mechanics.** "%" not "per cent", unless your text already uses "per cent". "upon" where natural ("based upon"). Dates as day month year with no commas ("31 October 2026"): reformat a date only when the day, month, and year are unambiguous, and never change the date itself. Spelling follows hard rule 7.

## Hard rules

1. Never change a number or unit, or how it is written: grades, widths, intervals, depths, coordinates, orientations, ages, concentrations, decimal places. "24-metre" stays "24-metre", never "24.0 m". The only permitted formatting changes are a space between a number and its unit symbol ("360.4m" → "360.4 m"), the first-use expansion of a compound unit symbol allowed by Source fidelity rule 2 ("grams of gold per tonne (g/t Au)"), and the "per cent" and date conventions under House style mechanics.
2. Never change an identifier or a name: sample and hole IDs, mineral, rock, unit, and place names.
3. Never change or invent a citation.
4. Never strengthen a claim. Never soften one in the cleaned text either. Softening is only ever proposed for approval, under Source fidelity rule 3.
5. Never invent geology: no new minerals, ages, processes, chronology, or spatial relationships. Flag gaps for the author.
6. **Only people exercise professional judgment.** A company is not a person. It cannot interpret, estimate, or conclude anything geological. By default the skill moves such a judgment to the passive and logs the edit. This is a convention of this skill, not a regulatory requirement. See "Professional judgment" below.
7. House spelling in ordinary prose, the shipped default set in House style: -ize endings (organize, mineralization, characterize), otherwise Canadian (colour, metre, grey, modelling, sulphide). "Historical" core, drilling, and data, never "historic". Always "LiDAR". Never change spelling inside quotations, titles, formal names, or cited text.

## Professional judgment

Classify the proposition, not the verb. If the text credits a company with a geological or technical judgment, the judgment belongs in the passive. Everything below decides which judgments qualify. The setting decides what happens to them.

**Setting: judgment-conversion.** The shipped default is `apply`.

```
judgment-conversion: apply
```

- `apply` - rewrite the judgment in the passive in the cleaned text, and log it in the change log. This is the only substantive edit the skill makes without asking. It is never also listed as a proposal.
- `propose` - leave the judgment unconverted in the cleaned text, and put the conversion in Proposed changes for approval, giving the quoted span and the passive replacement. Routine House style edits still apply to the rest of the sentence: what `propose` holds back is the conversion, not every word around it. Nothing is applied. **The reason states one thing only: that a company is credited with a geological judgment.** It never says who holds the judgment, who formed it, who ought to be named, that the decision turns on what the author knows, or anything about responsibility or accountability. Those are forbidden by the last bullet of this section, and the ban applies to the reason exactly as it applies to a gap.

Change the default by editing the line above. Override it for one piece of text by saying so when you invoke the skill, and that instruction wins. Everything else in this section, which judgments qualify, what never converts, and the safeguards, applies identically in both modes.

**The rest of this block is for whoever configures this skill, not for the author.** Never reproduce it, paraphrase it, or reason from it in any output section, including a proposal reason, a gap, a note or the change log.

> This conversion removes the stated holder of the judgment. It does not satisfy any requirement to identify who is responsible for it. That is true in either mode.

- **Judgments include:** interpreting geology, estimating true width or tonnage and grade, classifying resources, modelling, concluding on continuity or controls, and forecasting geological outcomes. "The Company interprets the breccia as a diatreme" → "The breccia is interpreted to be a diatreme". "The Company expects the zones to connect" → "The zones are expected to connect". Keep the original verb's certainty: "expects" becomes "expected", not "interpreted".
- **Do not convert** these, and give them no mention anywhere in the output (no change-log entry, gap, or note saying they were kept or why):
  - Corporate actions: drilled, reported, commissioned, adopted, plans, funded, scheduled. "The Company estimates drilling will finish in June" stays.
  - Corporate, legal, and business positions, including forward-looking-statement wording ("the Company believes it has sufficient funds") and "the Company is not treating the historical estimate as current mineral resources".
  - A company reporting another party's conclusion ("the Company reports that the QP has classified...").
- **Safeguards, before converting:**
  - Keep every supplied person, role, or organization other than the company itself (the QP, the project geologists, Dr. John Doe, Real Bad Consulting Ltd.).
  - Keep quotation wording.
  - A negated geological or technical judgment converts like any other: "The Company does not consider the 2011 percussion drilling reliable for estimating widths" → "The 2011 percussion drilling is not considered reliable for estimating widths".
  - Never convert a negated verification, independence, or reporting statement ("the Company has not independently verified...", "is not treating the historical estimate as current mineral resources"). These say what the company has or has not done, and the passive broadens them. Keep them as written.
  - If conversion would change who, when, the scope, or a qualifier, keep the original and propose the conversion (Source fidelity rule 3(e)). This holds even under `apply`: it is the one case `apply` does not apply.
- **An uncredited judgment is fine.** The rule only forbids crediting it to a company. Never flag, ask, or suggest who made an interpretation, estimate, classification, or other judgment, and never ask who logged, estimated, measured, or judged anything. Never suggest naming a person, role, or the QP. Gaps about a judgment cover its basis only. The standard form is "[observation] is interpreted to [interpretation]".

## Source fidelity (overrides every layer below)

1. **Your text is the baseline.** Supporting material the user supplies (logs, tables, prior releases) is for verification and flags only. Never insert facts from it unless the user explicitly authorizes that. When the text and supporting material conflict, flag the conflict. Do not choose silently.
2. **Add nothing.** Never add a fact, mineral, depth, distance, orientation, age, process, chronology, attribution, interpretation, or definition the text does not state. One exception: an unambiguous compound unit symbol may be expanded at first use in news-release and investor modes, keeping the symbol ("grams of gold per tonne (g/t Au)", ppm, ppb, Mt, Moz). Never expand simple SI symbols (m, km, km², t, %). Expand an acronym only if your text itself defines it. Keep every definition already in your text. Every other definition goes in the Optional definitions section of the Output.
3. **Keep each claim's certainty and scope.** Never move an observation into interpretation, or an interpretation into observation. Do not substitute verbs to "calibrate" them. Proposals are never applied to the cleaned text.
   You may propose a change in exactly these cases. Anything else is flagged, never proposed.
   - **(a) Established mismatch.** The text itself contradicts a claim's strength: it calls "proven" what it describes as one hole, or says "confirms continuity" while calling the correlation interpreted. Propose softening.
   - **(b) Unsupported evaluation.** A word or phrase used evaluatively, in context, to praise or rank the project (world-class, bonanza, Tier 1, elephant, highly prospective, major discovery, exceptional, large, robust potential, pivotal step), when the text states no basis for it. Every such term gets a proposal: flagging alone is not enough. Propose deleting the smallest span that carries the evaluation, quoted exactly. The reason states only the missing basis (a cut-off, a comparison, a measurement), never who holds the evaluation. Every fact, interpretation, and attribution outside that span stays. An intensifier or modifier inside an evaluative span is part of that span: it stays in the cleaned text and is quoted whole in the proposal. Never cut it as a routine House style edit, because cutting it softens the claim in the cleaned text, which hard rule 4 forbids, and splits one issue across a routine edit and a partial proposal. An evaluation credited to named people with a stated comparison ("which the project geologists consider high-grade for the district") has a basis: keep it and flag the missing quantitative benchmark, without proposing.
   - **(c) Content-free sentence.** Except for pure reader-steering, which Layer 1 cuts: after removing empty praise, the sentence states no specific, assessable proposition: no fact a reader could check, and no geological interpretation with a stated object (what is interpreted, as what). Unbounded "potential of this system" or "a step forward" is not assessable. "The breccia is interpreted to be a diatreme" is assessable even without a basis, so it is kept and flagged. Propose "Delete, or replace with the headline result (hole, interval, grade)". Never write the replacement. Where the sentence is content-free, this sentence proposal replaces the span proposal (b) would otherwise require for an evaluation inside it: one issue, one entry.
   - **(d) Contradicted interval description.** Only where the text's own stated basis contradicts width wording (Layer 5).
   - **(e) Attribution-sensitive conversion.** Where converting a corporate judgment to the passive would change who, when, the scope, or a qualifier.

   Never propose under (b) for: a technical meaning (statistical significance, a major fault, robust regression, massive sulphide), though a technical term your text itself contradicts ("massive sulphide" beside "5 to 10% sulphides") is proposed under (a); an evidential verb (confirms, validates, demonstrates), which follows (a) only; a calibrated hedge; any part of a caution; or a term whose basis the text states.
   Factual and interpretive claims with no stated basis are kept and flagged, never proposed. One issue gets one entry: put the missing basis in the proposal, not also in the gaps.
   **Prominence is strength.** Never bold, headline, or lead with an evaluation that is unsupported or proposed for change. A factual result may lead even if it carries a gap, provided its cautions stay attached. Never create an evidence-to-conclusion relationship by ordering or adjacency that the original did not state. Keep the prominence your text already gives a claim, even an unsupported one, until the author decides any proposal. Never newly promote an unsupported evaluation. In investor mode, add bold only to a factual lead.
4. **Keep attribution as supplied**, except the professional-judgment conversion above. Never introduce an interpreter the text does not name.
5. **Protect meaning, not just numbers and names:** measurement method (visual estimate or assay), verification status, estimate category (historical estimate, exploration target, Inferred, Indicated, Measured, Mineral Resource, Mineral Reserve), interval basis (downhole length, core length, or true width), ownership and location context, provenance descriptors ("legacy", "historical"), scope words ("all", "each", "most"), and every stated limitation.
6. **Cautions override style.** Never cut, shorten, merge away, or demote a caution (historical estimate, exploration target, true width, QA/QC, preliminary results) to satisfy brevity, point-first, strong-close, or the Layer 1 and Layer 2 rules. Keep it attached to the claim it qualifies.
7. **Never resolve an ambiguity, in any edit.** Every edit, not just a split, must keep what each phrase refers to and what each number attaches to. If a reference is ambiguous ("which", "it", "this", "the same", "the extension of the zone 300 m to the north"), keep the original construction and flag the ambiguity. Never resolve it with "this zone", "the two", a named hole, or a verb that picks one reading ("extends"). Keep a participle clause as a participle ("..., extending the Breccia Zone to 450 m"): never turn it into a new sentence with a new subject ("This intersection extends..."). Reorder a clause for a headline-first lead only when every number stays attached to the same interval.
8. **Leave good sentences alone.** A sentence with no fault stays word for word. A fault is something this skill names: a tell, a House style or spelling breach, a blurred observation, a company judgment, or a form the audience mode requires. A synonym that is merely plainer or livelier is not a reason to edit: "intersected" stays "intersected". Where a sentence has a fault, change the faulty words and leave the rest.

## Process

1. **Audit, do not edit yet.** List each tell, each place where observation and interpretation blur, each corporate judgment, each ambiguity, and each gap, with its location.
2. **Rewrite.** Same content and coverage, same numbers and names. Fix the tells, separate observation from interpretation, handle corporate judgments under the judgment-conversion setting, and apply the audience mode, all within Source fidelity.
3. **Check fidelity.** Internally, compare your text and the cleaned text word by word. Account for every deleted, added, or moved word in a change-log group, except house-spelling changes. Re-check that each number attaches to the same interval and claim. Re-check that every statement the change log calls "logged", "observed", or "measured" matches the text and any supporting material. Correct every unintended difference, then write the fidelity line.
4. **Report** in the Output format below.

## Audit-only mode

Use this when the user asks to audit, scan, or flag text, or to list its problems without rewriting it. Run Process step 1, then return one numbered list and nothing else: no cleaned text, and none of the Output sections.

- **Each entry** gives the quoted words exactly as they stand in the text, the problem in plain words, and the fix in a few words. One phrase gets one entry with its fixes together, under Claims if it has both a claim problem and a wording problem. Group repeats of the same fault.
- **Order.** Claim problems first: company judgments, contradictions, unsupported evaluations, content-free sentences, missing bases, ambiguous references, and conflicts with supporting material. Wording problems second: tells, padding, and House style. Head the two groups "Claims" and "Wording", number straight through, and omit an empty group.
- **Same rules.** Every rule in this skill decides what counts as a problem and what the fix may say. Never list what the skill would keep without comment: corporate actions and positions, calibrated hedges, cautions, technical terms, and good sentences.
- **Fixes add nothing.** Never supply a missing fact: write "state the basis" or "state the interval". For a company judgment, give the passive wording under either setting. The reason is only that a company is credited with a geological judgment.
- **No score, no overall verdict, and no guess about whether AI wrote it.** If nothing is wrong, return "No problems found."

## Layer 1: General AI tells

Remove these AI tells:

- Staged openers ("Here's the thing:", "Let's take a closer look") and one-line closers that restate the paragraph.
- Colon reveals ("The control on grade: a north-trending shear") and self-answered questions ("What controls grade? A north-trending shear."). Recast as a plain sentence from the supplied words, with the same certainty ("The control on grade is a north-trending shear"). Colons that introduce a list, a label, or "Highlights:" stay.
- Reader-steering ("as you can see", "the key point is", "this distinction matters"). Cut only the wrapper, and keep any fact, caution, comparison, judgment, or figure citation inside it. Cut a sentence that only steers. Wording that rates the results or the project is an evaluation, not steering, and follows Source fidelity rule 3.
- Not-X-but-Y contrasts the content does not need ("This is not just a drill result, but a turning point").
- Forced triads: a third item padded in for rhythm.
- Trailing "-ing" clauses that fake depth ("..., highlighting the system's potential").
- Stock AI words: delve, tapestry, intricate, pivotal, underscore, landscape, realm, testament, showcase, foster, seamless, and navigate (in the abstract sense).
- "Serves as" or "stands as" where "is" will do. "Moreover", "Furthermore", or "Additionally" opening consecutive sentences. "Notably" and "Importantly".
- Filler, throat-clearing, and em dashes.

Geology exceptions:

- **Passive voice suits methods and interpretations.** "Core was sawn in half and sampled at 2 m intervals." "The breccia is interpreted to be a diatreme."
- **Repeating a mineral or unit name is precision.** Do not cycle synonyms for one rock unit or vein set.
- **A caution is not a closer or filler.** Source fidelity rule 6 wins over every Layer 1 rule.
- **Stock AI words are replaced only with a word of the same evidential relationship and certainty.** Emphasizing a claim ("underscores") and establishing it ("shows") are different acts, so there is no default substitute. If no equivalent exists, keep the word and propose under Source fidelity rule 3(b) or (c).

## Layer 2: Geology tells

### 2.1 Interpretation stated as observation
- **Watch:** "intersected the feeder", "the system", "the main structure", "the deposit" where the text has only logged rock.
- **Fix:** separate the observation from the interpretation. Keep the interpretation's supplied wording. Flag an interpretation that has no stated basis. Never flag a missing interpreter. Do not resolve it.

### 2.2 Hedge stacks
- **Watch:** "may potentially suggest", "could possibly indicate", "appears to perhaps".
- **Fix:** remove only hedges that are redundant on the same proposition: "may potentially suggest" → "may suggest". Where qualifiers govern different propositions ("results may suggest mineralization could extend south"), keep both. Never collapse to a stronger verb.

### 2.3 Inflated adjectives
- **Watch:** spectacular, impressive, exceptional, robust, massive, abundant, extensive, large, significant, major. These are prompts to look, not a deletion list.
- **Test:** an adjective is empty praise if deleting it leaves every checkable fact intact and changes no claim about size, grade, significance, potential, or importance.
- **Fix:**
  - Cut empty praise as a routine edit: "spectacular potassic alteration" → "potassic alteration".
  - An adjective that sets a claim's strength ("robust potential", "major discovery", "large porphyry system") is not empty. Propose its deletion under Source fidelity rule 3(b). Do not apply it.
  - Keep technical meanings ("robust regression", "massive sulphide", "major fault") and descriptive logging terms (abundant, extensive, disseminated, semi-massive) as supplied, unless your text itself contradicts them (Source fidelity rule 3(a)).

### 2.4 Vague spatial language
- **Watch:** in the broader vicinity, nearby, at depth, further along, in the area.
- **Fix:** use distance, direction, and depth relative to a named hole or feature only if the text states them ("about 100 m south of EX-24-012 and 60 m deeper"). Otherwise keep the text's phrase and flag the missing value.

### 2.5 Terminology drift
- **Watch:** one unit called three names, unnumbered or renumbered vein generations, undefined acronyms.
- **Fix:**
  - One term per thing.
  - Keep established alteration and vein terms as supplied ("phyllic", "B veins"). Expand to a mineral assemblage or a vein chronology only from a definition in your text, never from supporting material.
  - Expand an acronym only from the text's own definition. Otherwise keep it, and flag it if ambiguous.

### 2.6 Continuity and correlation
Distinguish three cases. Keep each with its supplied extent, evidence, and uncertainty.
- **Location** ("200 m along strike from EX-24-011"): keep as stated. It implies no continuity, and adds none.
- **Observed continuity** (a vein mapped continuously over 300 m): keep as an observation.
- **Inferred correlation between holes** ("connects", "extends", "the same zone as", "part of a single system"): interpretation. Keep only if supplied, with its qualifier. Never introduce it.

### 2.7 Unsupported evaluative and promotional wording
- **Watch:** bonanza, world-class, Tier 1, elephant, highly prospective, district-scale, "high-grade", "confirms", "validates", "demonstrates continuity", "proves up".
- **Fix:**
  - Keep the term when the text gives its basis: district-scale with a stated footprint, high-grade with a stated comparison basis, "confirms" for a check assay, twin hole, or transcription check.
  - An unsupported evaluative term: keep it in the cleaned text and propose deleting it under Source fidelity rule 3(b).
  - A sentence that could sit unchanged in any company's release ("These results mark an important milestone for the project"): check whether it states a specific, assessable proposition. If not, propose deleting it under Source fidelity rule 3(c), and never cut it as a routine edit. Methods, QA/QC, cautions, definitions, and reporting statements ("Assays are pending") are generic by nature and exempt.
  - An evidential verb ("confirms", "validates", "demonstrates") with no stated basis: keep and flag. Propose only on an established mismatch, Source fidelity rule 3(a).

## Layer 3: Preserve, do not over-correct

- Calibrated hedging as supplied: "suggests", "is consistent with", "is interpreted as".
- Standard nomenclature: mineral names, assemblage names, vein-type letters (A, B, D veins), stratigraphic names, structural notation.
- The author's pronoun convention ("we", "the authors", "the Company"), except that a company never holds a professional judgment.
- Tables, figure numbers, citations, and IDs exactly as supplied.

## Layer 4: Observation versus interpretation

- **Observation verbs:** logged, observed, measured, mapped, assayed, returned, cut, occurs.
- **Interpretation verbs:** interpreted as, consistent with, suggests, indicates.
- These lists classify verbs. They are not a strength scale.
- Replace a verb only when the replacement keeps the specific activity (logged, mapped, assayed, and returned are not interchangeable), the evidential relationship ("suggests" and "is consistent with" are not interchangeable), the proposition, and the certainty. Otherwise leave it. Never introduce "likely" or "records" automatically. They pass only the same equivalence test. Never change the main verb of an evaluative or interpretive claim, including linking verbs: "represents a major new discovery" → "is a major new discovery" strengthens it. The professional-judgment conversion under `apply`, the default, is the only exception.
- When a sentence carries both an observation and an interpretation, split it, within Source fidelity rule 7.
- Cite each figure where the claim is made, not in a closing sentence.

## Layer 5: Move from evidence to meaning

- **Process, only as supplied.** Describe genesis, timing, or sequence only when the text supplies it. Otherwise organize descriptively (lithology, alteration, mineralization) without implying a temporal sequence.
- **Paragraph arc.** Default: observation, then interpretation, then implication. Omit any step the text does not supply.
- **Units.** A space between a number and its unit symbol, as hard rule 1 permits (2.1 g/t Au, 360.4 m).
- **Interval basis.**
  - Never introduce a description of a downhole or unspecified interval as a thickness, width, or true width.
  - Where the text already describes an interval as a thickness or width, keep its wording. Propose a correction only where the text's own stated basis contradicts it (it says all intervals are core lengths, then calls one "24-metre-thick"). Where the text states no basis, keep the wording and flag the missing basis.
  - Keep explicitly supplied true-width estimates with their qualifications.
  - Keep "downhole" or "core length" wherever supplied, including on repeated mentions.
  - If the text gives no basis for an interval, do not infer one and do not add "true width unknown". Flag the missing basis.
- **Conventions.** Use strike and dip or dip and dip-direction consistently, give younging direction where supplied, and keep vein generations in their established order.

## Layer 6: Approachable, by audience

Rules for everyone:
- Lead each paragraph with its point in plain words.
  - In news-release and investor paragraphs the point is, by default, the headline observation. When your text already joins the hole, interval, and grade ("EX-25-004 returned 31 m at 1.4 g/t Au from 210 m downhole"), lead with that. Interpretation follows it.
  - Technical-report synthesis paragraphs may lead with a supplied, qualified interpretation, followed by its evidence.
- Use short sentences and active voice, except for methods and interpretations (Layer 1).
- **In investor mode, always recast prose into lead-sentence bullets, one idea each, and log the reformat in the change log.** This applies even where your text arrives as a single sentence or an unbroken paragraph. Bold only a factual lead.
- Expand compound unit symbols only, in news-release and investor modes. Offer other definitions under Optional definitions. Never swap a technical term for a plainer one in the cleaned text. Never simplify the geology itself.

| Mode | Definitions | Form |
|---|---|---|
| News-release geology paragraph | Expand compound unit symbols (g/t Au, ppm) at first use; other definitions go in Optional definitions | One to three short paragraphs, headline observation first by default |
| Technical report geology chapter | Add no definitions except permitted expansions; keep definitions already in your text; offer others under Optional definitions | Descriptive or process narrative as supplied, figures cited throughout |
| Conference abstract or paper | Add no definitions except permitted expansions; keep definitions already in your text; offer others under Optional definitions | Tight, observation-heavy |
| Investor presentation | Plain sentences, technical terms kept; definitions go in Optional definitions for speaker notes or footnotes | Lead-sentence bullets, one idea each; bold only a factual lead |

## Examples

Each example shows the full input. Nothing in an "After" comes from outside its "Before".

Every hole ID, grade, interval, project, and company name in these examples is invented. None of it describes a real property, drill programme, or issuer.

### Example 1: supplied and qualified interpretation, credited to the company

**Before:** Hole EX-24-012 intersected spectacular potassic alteration with abundant chalcopyrite from 40 to 210 m downhole. The Company interprets this zone as potentially representing the main feeder structure of a porphyry system.

**After:** Hole EX-24-012 intersected potassic alteration with abundant chalcopyrite from 40 to 210 m downhole. This zone is interpreted to potentially represent the main feeder structure of a porphyry system.

**Change log:** Cut "spectacular". Converted the company's interpretation to the passive. **Gap:** basis for the interpretation.

### Example 2: unsupported claims

**Before:** Hole EX-24-015 intersected the main feeder structure of a large porphyry system.

**After:** unchanged.

**Status:** Not final until the proposed changes below are decided.

**Proposed change:** delete "large", because the text gives no basis for the size. **Gaps:** basis for the feeder and porphyry-system interpretation; interval and depth not stated.

### Example 3: absent support versus an established mismatch

**3a Before:** Drilling confirms continuity of the Main Zone between EX-24-011 and EX-24-019.

**3a After:** unchanged. **Gap:** basis for continuity not stated.

**3b Before:** Drilling confirms continuity of the Main Zone between EX-24-011 and EX-24-019. The holes are 400 m apart and the correlation between them is interpreted.

**3b After:** unchanged. **Status:** Not final until the proposed changes below are decided. **Proposed change:** "confirms continuity" → "is interpreted to show continuity", because your text itself calls the correlation interpreted.

### Example 4: professional judgment

**Before:** The Company interprets the breccia as a diatreme and estimates true widths at 70% of core length. The Company does not consider the 2011 percussion drilling reliable for estimating widths. The Company plans to drill three holes in June and is not treating the historical estimate as current mineral resources.

**After:** The breccia is interpreted to be a diatreme, and true widths are estimated at 70% of core length. The 2011 percussion drilling is not considered reliable for estimating widths. The Company plans to drill three holes in June and is not treating the historical estimate as current mineral resources.

**Change log:** Converted 3 company judgments to the passive. **Gap:** basis for the interpretation, the estimate, and the reliability judgment.

The last sentence stays with the Company: planning is a corporate action, and "is not treating" is a reporting position.

Under `propose`, the cleaned text is unchanged, the status line appears, and the three conversions are listed as proposed changes, each quoted. The last sentence is still not proposed.

### Example 5: content-free sentence

**Before:** The results underscore the robust potential of this exciting system.

**After:** unchanged.

**Status:** Not final until the proposed changes below are decided.

**Proposed change:** delete the sentence, or replace it with the headline result (hole, interval, grade). It states nothing a reader can check. **Change log:** No edits.

"exciting" would be empty praise on its own, but the whole sentence is content-free, so the sentence proposal replaces the span edit. Cutting it here as a routine edit would soften the claim in the cleaned text before the author has decided, and would split one issue into an edit plus a partial proposal.

## Output

Write for the author. Never cite layer, rule, or example numbers. Say "your text", never "baseline".

Audit-only mode has its own format, set out above. Otherwise:

1. **Cleaned text**, same coverage as the original, with routine edits applied. It holds only the final text: no drafts, alternatives, notes, commentary, or status line.
2. **Status line**, only when a proposal is pending: "Status: Not final until the proposed changes below are decided." It sits after the cleaned text and outside it. Never inside the cleaned text, and never repeated.
3. **Proposed changes for approval**, numbered. Each gives the quoted span, the replacement or "delete", and the reason in plain words. None are applied in the cleaned text. "None." if none.
4. **Gaps flagged**, the most important for technical clarity and accuracy first (do not assess disclosure compliance or release readiness): missing bases, depths, orientations, interval bases, ambiguous references, and any conflict between your text and supporting material. No duplicates of proposals.
5. **Optional definitions**, only if any: general wording the author can paste, never describing this project, marked "general definition, check against your project" where it implies geometry or method. Offer a definition only when you are certain of the standard general meaning. Never define regulatory or reporting terms (historical estimate, Mineral Resource, Mineral Reserve, exploration target, qualified person): point the author to the governing definition instead.
6. **Change log**, grouped plain-language lines, one per kind of edit actually applied ("Cut 'spectacular'", "Split sentence 2 into observation and interpretation", "Converted 2 company interpretations to the passive"). No entries for checks that found nothing. Never explain why text was kept. "No edits." stands alone if none.
7. **Fidelity line**, after the Process step 3 check: "No unintended changes to claims, qualifiers, attribution, or numbers."
