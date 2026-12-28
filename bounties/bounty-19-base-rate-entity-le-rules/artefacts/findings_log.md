# Findings log: `bre.le` version 1.0

File: SHA-256 `990fb93903b6b54bc181f949dc83d3ecd1c12f790c9d7219423fa1078ac01d15`. Reasoner: LogicalEnglish2 `a4c314b39721ea2838b1a39ecb394bf9ce0e3910`, SWI-Prolog 9.0.4. Measured on 28 December 2026.

The rules, the scenarios and these checks were prepared by an AI model working from the Act. No practitioner has reviewed them yet. That is what Bounty #19 is for.

## Check results

| Check | Result |
|---|---|
| Embedded tests | 2,281 of 2,281 pass |
| Verifier | 0 issues |
| Same file on the newest upstream engine (`8a7e8678`, 23 Dec 2026) | 2,281 of 2,281 pass |
| **Second calculator:** a separate program written from the Act and LCR 2019/5, compared on 2,500 random fact sets, many placed on or near the exact limits | 0 mismatches |
| **Independent re-derivation:** 32 scenarios worked by a separate agent from the Act alone | All 32 agree (see `independent_check.md`) |
| **Published examples:** the ATO's five on its company tax rate page (P1 to P5), and LCR 2019/5 examples 1.1, 1.2, 1.5, 1.6 and 2.2 to 2.4 at current rates and limits (D1, D2, D4, D6, E5, E3, E2) | Same outcome in all |
| **Drop one fact:** each fact of each scenario removed in turn, 3,218 runs | See below |
| **Change one value:** each amount, year and percentage changed in turn, 4,117 runs | 2,544 match the second calculator; 1,573 invalid values refused; 0 mismatches |
| **Break the rules on purpose:** limits moved, comparisons and signs flipped, whole rules deleted, 224 changes | 218 caught by the tests, 6 not caught (explained below) |

Two checks were not run in full on this exact hash. The independent re-derivation and the first pass of "break the rules" used an earlier draft with the same rules and 15 fewer scenarios. The changes that draft's tests missed were run again on this file.

The second calculator and the rules were written by the same model. They can share a misreading of the Act. They cannot easily share an arithmetic slip.

### Drop one fact: 3,218 runs

| What happened to the tax rate | Runs |
|---|---|
| Named a missing fact | 2,894 |
| Same answer, because the fact did not matter | 138 |
| Refused with a reason | 106 |
| Gave an answer because the dropped fact was the one causing the refusal or question | 79 |
| **Gave a different answer without saying so** | **1** |

The one: in scenario D9 the company has a share of a trust directly and another share of it through a second trust. If the direct share is left out, the file cannot tell, because the preparer has confirmed the list is complete. This is the limit declared in the file's header.

For the franking answers, no run gave a different rate or a different maximum credit without saying so. In 4 runs the dropped fact was the credit shown on the distribution statement. The file then gives the maximum credit and says nothing about the actual one.

### The six changes the tests did not catch

- Three swap `> 0` for `>= 0` in front of a division. A trust with nil net income is refused before it gets there, and a company with nil income has no percentage either way.
- Two change what happens when passive income is exactly a thousandth of a cent over 80%. The margin is there for rounding, and no real amount lands on it.
- One changes what happens when the credit on the statement equals the maximum. Both versions give the same number.

## What our own testing found and fixed before this version

| # | Fault in an earlier draft | Found by | Fix | Scenario |
|---|---|---|---|---|
| 1 | The check that a trust's income by kind adds up to its total never fired. The engine silently ignored the "not equal" sign we had used | Hand-worked scenarios | Rewritten as two comparisons, with a dollar allowed for rounding | K4, K4b to K4e |
| 2 | A trust's income stated with nobody holding a share in it was ignored | Drop one fact | Asks who holds the share | N20, N24, N25 |
| 3 | A dividend stated with no recipient was ignored | Drop one fact | Asks for the recipient | N21, N22, N23 |
| 4 | Without the income year, or without the confirmation about exclusions, the franking answer was silently absent | Drop one fact | Names the missing fact | O9, O10 |
| 5 | A scenario title containing the word "is" was dropped by the engine with all its tests | Counting the tests | Title changed; the test count is now checked against the file | D3 |
| 6 | Some exact limits and paired checks had no test of their own. The rules were right; the tests were thin | Break the rules | Scenarios added | C12, C13, D19, E17, J10, K4e, N25, O13, O14 |

## Limits we are declaring

- The file cannot tell that one item was left out of a list the preparer has confirmed as complete.
- Aggregated turnover is a stated figure. The file does not find connected entities or affiliates.
- Whether a payment is rent, a royalty or a fee for service, and how a trust's expenses are shared between kinds of income, are the preparer's judgement.
- A margin of 14 cents is allowed when checking that a dividend's franking credit is not more than three sevenths of the dividend.
- The provisions were read from Tax Genii's copy of the ATO legal database on 28 December 2026. We searched for 2026 changes to ss 23, 23AA and 23AB and found none. **Please tell us if you know of one.**
