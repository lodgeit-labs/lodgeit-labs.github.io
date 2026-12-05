# What changed in revision 3.1

**File:** `05-div36_rev3_1.le.txt`, SHA-256 `5bba2b018a6bec98afe2657b37c60e68bd3749ed91e600cf78f4b975d66c2bc2`, 157,516 bytes.
**Supersedes:** revision 3, `div36_rev3.le`, SHA-256 `ace4a35200ed0887471e87cccf5b37c4ea9de6e36c985a2ba36b9b6681da5dc7`.
**Measured on:** LogicalContractsOrg/LogicalEnglish2 @ `a4c314b`, SWI-Prolog 9.0.4.
**Status:** current draft. **Not accepted.** No practitioner has signed this file. It will go to the reviewer for confirmation.

---

## Where 3.1 sits

| Revision | Built | Why | Outcome |
|---|---|---|---|
| 1 | 2 Sept 2026 | First statement of Division 36 loss sequencing as Logical English (Bounty #11) | Five reviewers, all FIX; 18 findings; revision 2 built from the adjudication |
| 2 | 26 Sept 2026 | Bounty #12 — rebuilt after round one | First verdict 8 Nov 2026: **FIX, eight findings** |
| 3 | 9 Nov 2026 | Built in response to those eight findings | 321 tests, all passing; verifier clean |
| **3.1** | **21 Nov 2026** | **Closes four further holes found by our own testing of revision 3** | **414 tests, all passing; verifier clean** |

Revision 3 was never offered for review as a separate round; it exists because the reviewer's findings needed answering before anything could be put back in front of a practitioner. Revision 3.1 is the draft that will go to him for confirmation.

---

## The eight findings on revision 2 — D.M., CPA

Received 8 November 2026. Top-level verdict: **FIX**.

| # | Finding | Severity | Reproduced on revision 2 | What revision 3 does | Proving scenario(s) |
|---|---|---|---|---|---|
| F1 | Outgoings and foreign tax on a **split** receipt never reduce net exempt income | high | **Yes** — net exempt income 6,000 and taxable income 2,000; correct is 5,100 and 1,100 | New inputs: outgoings and foreign tax **attributable to the exempt part** of a split receipt, added to the s 36-20(1) sums. An amount stated against the whole split receipt is **refused** — these rules do not apportion | R3-F1a, R3-F1b, R3-F1c, R3-F1d |
| F2 | Two loss rows from the **same year** each take the full available amount | high | **Yes** — 7,000 applied against 5,000 available; carry-forward of **−1,000** | **Refused**, with the reason "combine them into one". A combined single amount computes correctly | R3-F2a, R3-F2b |
| F3 | An uncharacterised receipt (G4) still gives figures | medium | Yes — G4 proved deducted 0, taxable income 0 | Refused as a **missing input**, naming the receipt's character; no figures | G4 (rewritten) |
| F4 | A split receipt's assessable part left out of assessable income passes as proven | medium | per D.M. — taxable income 1,892, proven | **Required confirmation** that assessable income includes every split receipt's assessable part; without it, a missing input | R3-F4a, R3-F4b, R3-F4c |
| F5 | A missing core input gives silence | medium | per D.M. | A missing assessable income, other deductions or limited deductions is named as a **missing input** | R3-F5a, R3-F5b, R3-F5c |
| F6 | The comment on the net-exempt-income-nil rule claims it covers a no-receipt year | low | — | Comment corrected | — |
| F7 | The s 36-15(4) comment says "equal or exceed"; the Act says "exceed" | low | — | Comments now state the Act, and record the equality placement as our reading of it; the figure is unchanged (Test B) | Test B |
| F8 | DM-2 has no foreign tax, so it passes for the wrong reason | low | — | DM-2 kept as a plain loss year and annotated; foreign tax on exempt income is now exercised by R3-F1a and Test C | R3-F1a, Test C |

His three questions, and what we did with them:

- **Missing limited deductions.** He suggested treating it as nil with a stated assumption. We **refuse, naming it** ("enter 0 if none") instead. This is a deliberate difference from his suggestion and is the one point in revision 3 that we would ask him to rule on rather than simply adopt.
- **Confirming assessable income.** Adopted as he asked — a required declaration.
- **A fact that is simply wrong.** Refused rather than absorbed. Applied to whole-receipt amounts on a split receipt and to two loss rows from one year.

---

## What revision 3.1 changes

Four holes that revision 3 still had. All four were found by dropping each input fact of each scenario in turn and re-running — 519 runs — and looking at the ones that still produced a figure with nothing marked unknown.

| # | Hole | What 3.1 does | Proving scenario(s) |
|---|---|---|---|
| H1 | A split receipt was marked as split but its three parts were not given: the receipt counted as exempt income of **nil**, and figures came out | **Refused**: "missing input: the parts of a split receipt (exempt, assessable and non-assessable non-exempt)" | R31-H1; plus R31-H1 derived from R-1, R-2 and R-3 |
| H2 | A receipt's character was stated but the receipt itself was never received: the character fact was ignored | **Refused**: "missing input: receipt amount (character given, amount not given)". Two guards — one for a character fact, one for a bare parts fact | R31-H2 |
| H3 | Losses brought forward could be dropped entirely: the rules computed as though there were none | **A required statement**: one fact per loss year, or "has no losses brought forward into the year". Neither: "missing input: losses brought forward (state each loss year and amount, or that there are none)". Both: "losses brought forward: stated as none and also stated (remove one)" | R31-H3a, H3b, H3c, H3d |
| H4 | Outgoings or foreign tax on exempt income could be dropped: treated as nil | **A required year-level confirmation** wherever an exempt or split receipt is received: "has stated all outgoings and foreign tax on exempt income in the year". Without it: "missing input: confirmation that all outgoings and foreign tax on exempt income are stated (confirm it also where there are none)" | R31-H4 |

**Scenario changes are additive.** The new statements were added so that every existing expected figure is unchanged: 36 scenarios gained the outgoings and foreign tax confirmation, 3 gained "has no losses brought forward", and all 321 revision 3 tests still pass.

### A limit we are declaring rather than fixing

The rules can tell "none stated" from "none". They cannot tell that **one of several stated items** was left out — one loss year from a list of loss years, one receipt, one outgoing, or one foreign-tax amount — or that a whole receipt was left out along with its character. Completeness of those lists rests on the preparer's statements.

This is stated in the file's own header. When we dropped one item from a stated list, 13 of 519 runs still produced a figure with nothing marked unknown; every one of them is this declared limit, and none of them came from an unstated default.

---

## Measured

| | Revision 2 | Revision 3 | Revision 3.1 |
|---|---|---|---|
| Rule clauses, each with a subsection comment above it | 51 | 61 | **68** |
| Scenarios / embedded test cases | 36 / 205 | 48 / 321 | **58 / 414** |
| Full suite | 205/205 | 321/321 | **414/414** |
| Verifier issues, including untested predicates | 0 | 0 | **0** |

Counting method, so the numbers can be checked: test cases `grep -c 'expects answers'`; scenarios `grep -c '^scenario '`; rule clauses are the non-indented lowercase lines between the knowledge-base line and the first scenario.

Timings are hardware-dependent and we give both: **35 s** on the machine that built the file, **28 s** on a second machine. The full run is in `06-div36_rev3_1_test_run.txt`, byte for byte as it came out.

The suite is not vacuous: changing one expected figure makes that test fail with the rules' own answer.

A separate checker — which had not seen the rules or their expected answers — worked out five cases from the Act alone, reading ss 36-15 and 36-20 through Tax Genii. All five matched the revision 3 figures on every output. Revision 3.1 changes no expected figure, so those five still hold.

---

## What a caller must now send

If you are calling these rules from a product, this is the whole of the change from revision 2.

**Refusals that begin `missing input:` mean "ask the user for this" — not "out of scope".** Show them as a clarification.

- `missing input: assessable income`
- `missing input: other deductions`
- `missing input: limited deductions (enter 0 if none)`
- `missing input: the character of a receipt (exempt income, not assessable and not exempt, or a split receipt)`
- `missing input: receipt amount (character given, amount not given)`
- `missing input: the parts of a split receipt (exempt, assessable and non-assessable non-exempt)`
- `missing input: losses brought forward (state each loss year and amount, or that there are none)`
- `missing input: confirmation that all outgoings and foreign tax on exempt income are stated (confirm it also where there are none)`
- `missing input: confirmation that assessable income includes the assessable part of every split receipt`

**Refusals that mean the fact set is wrong**, and should be put back to the preparer as an error rather than a clarification:

- `split receipt: outgoings stated for the whole receipt (state the amount attributable to the exempt part)`
- `split receipt: foreign tax stated for the whole receipt (state the amount attributable to the exempt part)`
- `losses brought forward: more than one amount from the same loss year (combine them into one)`
- `losses brought forward: stated as none and also stated (remove one)`

**New input facts the intake has to send:**

- `<taxpayer> has no losses brought forward into <year>.` — when there are none
- `<taxpayer> has stated all outgoings and foreign tax on exempt income in <year>.` — whenever an exempt or split receipt is sent, including where there are no outgoings or foreign tax
- `<taxpayer> incurs revenue outgoings of <amount> attributable to the exempt part of <receipt>.`
- `<taxpayer> pays foreign tax of <amount> attributable to the exempt part of <receipt>.`
- `<taxpayer> includes the assessable part of every split receipt in assessable income in <year>.`

**A receipt's character is no longer an "unknown".** A missing character is now a `missing input:` refusal. Residency and corporate status are still returned as unknowns, and a figure reached only on an unknown is still not proven.

**Unchanged:** the input templates, the query names, and the wording of every existing figure.

---

## What this file does not claim

- **No practitioner has signed it.** Revision 1 had five reviewers; revision 2 has one verdict so far. Nothing here is ratified by anyone.
- **Scope.** A single non-corporate, Australian-resident individual; s 26-55, 36-10, 36-15, 36-20 and 4-15 ITAA 1997. Part-year residency, the primary production / non-primary production split, s 393-5, Division 35 and Division 245 are out of scope, as the header states.
- **Lists.** See the declared limit above.
- **Apportionment.** These rules do not apportion. Where a split receipt's outgoings or foreign tax relate only to part of it, you state the exempt-part amount; the rules refuse rather than guess.

---

## The pin

Revision 2's 205 test cases were measured on LogicalEnglish2 @ `445b4da`. That commit predates the 1 October 2026 history rewrite of the reasoner's upstream repository and is **no longer reachable** there. It is preserved as tag `le2-pin-445b4da` in `lodgeit-labs/le2-pins`, and its rewritten counterpart `3b833d7` is code-identical apart from one deleted documentation file. Run at `3b833d7` on 5 October 2026, revision 2 passes 205/205.

Revision 3 and 3.1 are measured on `a4c314b` (upstream main, 7 November 2026), which **is** reachable today. Same SWI-Prolog, 9.0.4. If you cannot reproduce a number in this file, tell us which pin you are on before anything else — that is the first question we will ask.

---

*LodgeiT Labs, 21 November 2026. The file, its test run and their fingerprints are in this pack; the manifest is `MANIFEST-3.1.txt`.*
