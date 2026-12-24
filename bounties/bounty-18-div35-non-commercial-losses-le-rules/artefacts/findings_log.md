# Findings log: `div35.le` version 1.0

File: SHA-256 `000d5e196475989f8489f7dac4b92f22bbc94559c30bce44a3f1e3d566177e75`. Reasoner: LogicalEnglish2 `a4c314b39721ea2838b1a39ecb394bf9ce0e3910`, SWI-Prolog 9.0.4. All results below were measured on this hash on 24 December 2026, except the independent re-derivation: it was done from the facts of 28 scenarios while the file was in draft, and this version gives the same answers to them.

The rules, the scenarios and these checks were prepared by an AI model working from the Act. No practitioner has reviewed them yet. That is what Bounty #18 is for.

## Check results

| Check | Result |
|---|---|
| Embedded tests | 1,290 of 1,290 pass |
| Verifier | 0 issues |
| Same file on the newest upstream engine (`8a7e8678`, 23 Dec 2026) | 1,290 of 1,290 pass |
| **Second calculator:** a separate program written from the Act, compared on 2,500 random fact sets, many placed on the exact thresholds | 0 mismatches |
| **Independent re-derivation:** 28 scenarios worked by a separate agent from the Act alone | Deductible and deferred amounts agree in all 28 (see `independent_check.md`) |
| **Drop one fact:** each fact of each scenario removed in turn, 3,620 runs | See below |
| **Change one value:** each amount, year, percentage and count changed in turn, 3,751 runs | 2,520 match the second calculator; 1,177 invalid values refused; 28 ask for a fact that now matters; 26 refused, as the second calculator says; 0 mismatches |
| **Break the rules on purpose:** thresholds moved, comparisons and signs flipped, whole rules deleted, 245 changes | 241 caught by the tests, 4 not caught (explained below) |
| Runs with the Division 36 rules (revision 3.1) | Division 36 passes 4,000 of net exempt income; this file cuts an 8,000 deferral to 4,000, as worked by hand |

The second calculator and the rules were written by the same model. They can share a misreading of the Act. They cannot easily share an arithmetic slip.

### Drop one fact: 3,620 runs

| What the file did | Runs |
|---|---|
| Named a missing fact | 3,342 |
| Refused with a reason | 107 |
| Gave the same figure, because the fact did not matter | 105 |
| Gave a figure because the dropped fact was the one causing the refusal or question | 65 |
| Gave no answer (one leftover fact, nothing to assess) | 1 |
| **Gave a different figure without saying so** | **0** |

### The four changes the tests did not catch

- Two swap `>` for `>=`, and `<` for `=<`, in the "smaller of" and "larger of" helpers. When the two numbers are equal, both versions give the same number. There is nothing to catch.
- Two delete one of a pair of missing-fact checks: "who carries on the activity" and "kind of asset". In the scenarios that test them, the twin check asks the same question, so the answer does not change.

## What our own testing found and fixed before this version

| # | Fault in an earlier draft | Found by | Fix | Scenario |
|---|---|---|---|---|
| 1 | An asset with no stated kind was left out silently, so a test could be failed wrongly | Drop one fact | Asks for the kind of asset | K29, K35 to K39 |
| 2 | Leaving out "it is a car" counted the car | Drop one fact | Asks whether an asset is a car or similar vehicle | K30, K31, K32 |
| 3 | Leaving out "it is a private dwelling" or "a tenant's fixture" counted the property | Drop one fact | Asks for its status | K33 |
| 4 | The deferred amount came out as nil in ordinary cases | Hand-worked scenarios | Sum rewritten (see the engine note) | A1 |
| 5 | The ATO safe harbour could be entered as the Commissioner's discretion, which would release an earlier deferred loss the ATO says stays deferred | Reading the 2026 return instructions | Refused | R29 |
| 6 | Breaking the rules on purpose showed exact thresholds and paired checks with no test of their own. The rules were right; the tests were thin | Break the rules | 51 scenarios added | L1 to N10 |
| 7 | It was unclear whether an FHSS released amount was already inside other assessable income | Independent re-derivation | Input reworded | C5 |

## Engine note

At the pinned commit, the reasoner misreads a sum that mixes a phrase with a capital-letter variable at the end: `the gross amount - U` is read as `U` alone, with no warning. Nothing in this file uses that form, and we inspected every sum as the engine compiled it. The newest upstream version reads it correctly. A search of the published `div36_rev3_1.le`, `div36_rev2.le` and `cgt_a1_v1.3.le` found no use of it.

## Limits we are declaring

- The file cannot tell that one item was left out of a list the preparer has confirmed as complete.
- Each fact set covers one income year. The file does not carry its own deferred amount into the next year.
- Whether the activity is a business, which amounts are attributable to it, and market values are the preparer's judgement.
- Neither of the 2026 tax reform Acts we checked (Nos 49 and 71) appears to amend Division 35. We read them through a summarising tool, and items 1 to 7 of one part of Act No 49 were not visible to it. **Please tell us if you know of a change.**
