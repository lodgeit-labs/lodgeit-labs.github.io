# Independent check

A separate AI agent was given the text of Division 35 and the bare facts of 28 scenarios, in random order, with every expected answer removed. It did not see the rules file, the test results or our working. It re-derived every figure from the Act.

**Result: the deductible and deferred amounts agree in all 28 cases.** Two supporting figures differ, explained below.

This is a check by a second machine reading of the Act, not by a practitioner. That is what the bounty is for.

| Scenario | File: deductible / deferred | Independent: deductible / deferred | Agree |
|---|---|---|---|
| A3 income test one dollar short | 19,999 / 6,001 | 19,999 / 6,001 | yes |
| A5 no income at all | 0 / 7,000 | 0 / 7,000 | yes |
| B4 chain year 4 test passed | 25,500 / 0 | 25,500 / 0 | yes |
| B6 deferred loss fully absorbed | 15,000 / 0 | 15,000 / 0 | yes |
| C1 requirement at the line | 25,000 / 6,000 | 25,000 / 6,000 | yes |
| C3 requirement all four parts | 25,000 / 6,000 | 25,000 / 6,000 | yes |
| C4 excess disregarded | 31,000 / 0 | 31,000 / 0 | yes |
| C5 FHSS amount disregarded | 31,000 / 0 | 31,000 / 0 | yes |
| C6 taxable income not below nil | 25,000 / 6,000 | 25,000 / 6,000 | yes |
| C7 earlier tax losses reduce the figure | 31,000 / 0 | 31,000 / 0 | yes |
| C8 high income and a deferred loss in a profit year | 40,000 / 15,000 | 40,000 / 15,000 | yes |
| D3 third profit year | 16,000 / 0 | 16,000 / 0 | yes |
| D4 break even not a profit | 12,000 / 3,000 | 12,000 / 3,000 | yes |
| E4 partly private use | 12,000 / 8,000 | 12,000 / 8,000 | yes |
| E5 private dwelling not counted | 12,000 / 8,000 | 12,000 / 8,000 | yes |
| E7 two properties of equal value | 20,000 / 0 | 20,000 / 0 | yes |
| F3 car not counted | 12,000 / 8,000 | 12,000 / 8,000 | yes |
| F5 real property not counted as other asset | 12,000 / 8,000 | 12,000 / 8,000 | yes |
| F8 test passed but income requirement failed | 18,000 / 12,000 | 18,000 / 12,000 | yes |
| G2 primary production at the line | 12,000 / 8,000 | 12,000 / 8,000 | yes |
| G3 net capital gain left out | 20,000 / 0 | 20,000 / 0 | yes |
| G4 exception does not need the income requirement | 20,000 / 0 | 20,000 / 0 | yes |
| H2 exempt income with a test passed | 29,000 / 0 | 29,000 / 0 | yes |
| H3 exempt income in a profit year | 14,000 / 0 | 14,000 / 0 | yes |
| H4 exempt income spans both losses | 10,000 / 2,000 | 10,000 / 2,000 | yes |
| H5 exempt income exceeds the losses | 10,000 / 0 | 10,000 / 0 | yes |
| J1 part year estimate | 20,000 / 0 | 20,000 / 0 | yes |
| K6 market value not stated | asks for market value | asks for market value | yes |

## The two differences

- **C7, taxable income.** The file reports 252,000 *before* tax losses of earlier years. The checker reported 232,000, after taking off the 20,000 loss. Same calculation, different label.
- **H3, income requirement figure.** The file gives 80,000, using the deferred loss as brought in. The checker gave 83,000, using it after s 35-15. Neither is near $250,000, so the result is the same. This is question 6 for reviewers, and the file refuses where it would matter (scenario R9).

## Where the checker was least sure

- **H3.** Does s 35-15 reduce a loss brought forward, or only the excess of the current year? It took the file's reading but called the other "a serious competing reading", citing s 35-20(3)(a). This became **question 5**.
- **H2.** Does s 35-15 do anything in a year a test is passed? It took the file's reading. This is **question 2**.
- **C5.** The original facts did not say whether the FHSS released amount was already inside other assessable income. The input now says so.
- **C6.** The Act's text given to it does not say taxable income stops at nil for the income requirement. The file relies on s 4-15 and the ATO's published guidance.

## Limit of the check

The instructions defined "makes no difference" as "no excess and no reduction possible". That hinted that exempt income could matter without an excess, so H3 was not perfectly blind. The checker pointed this out itself.
