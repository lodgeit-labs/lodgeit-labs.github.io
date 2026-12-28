# Independent check

A separate AI agent was given the text of the provisions and the bare facts of 32 scenarios, in random order, with every expected answer removed. It did not see the rules file, the test results, our working or LCR 2019/5. It worked out every figure from the Act.

**Result: all 32 agree**, on assessable income, passive income, tax rate, which test failed, franking rate and franking credit.

This is a check by a second machine reading of the Act, not by a practitioner. That is what the bounty is for.

| Scenario | File: passive of total; rate | Independent: passive of total; rate | Agree |
|---|---|---|---|
| A2 exactly 80 per cent | 800,000 of 1,000,000; 25% | 800,000 of 1,000,000; 25% | yes |
| A3 one dollar over 80 per cent | 800,001 of 1,000,001; 30% | 800,001 of 1,000,001; 30% | yes |
| A5 turnover exactly 50 million | 0 of 9,000,000; 30% | 0 of 9,000,000; 30% | yes |
| A7 nil assessable income | 0 of 0; 25% | 0 of 0; 25% | yes |
| B3 equipment hire | 90,000 of 100,000; 30% | 90,000 of 100,000; 30% | yes |
| B9 lender interest | 0 of 100,000; 25% | 0 of 100,000; 25% | yes |
| B10 lender with rent | 85,000 of 100,000; 30% | 85,000 of 100,000; 30% | yes |
| B12 sale of business premises | 900,000 of 1,000,000; 30% | 900,000 of 1,000,000; 30% | yes |
| C1 portfolio dividend | 100,000 of 120,000; 30% | 100,000 of 120,000; 30% | yes |
| C2 non-portfolio dividend | 0 of 120,000; 25% | 0 of 120,000; 25% | yes |
| C3 voting interest exactly 10 per cent | 0 of 120,000; 25% | 0 of 120,000; 25% | yes |
| C5 finance share dividend | 100,000 of 120,000; 30% | 100,000 of 120,000; 30% | yes |
| C7 the credit tips the test | 100,000 of 124,000; 30% | 100,000 of 124,000; 30% | yes |
| C8 two dividends one of each | 100,000 of 300,000; 25% | 100,000 of 300,000; 25% | yes |
| C10 pure holding company | 0 of 1,000,000; 25% | 0 of 1,000,000; 25% | yes |
| D1 half share of a mixed trust | 400,000 of 500,000; 25% | 400,000 of 500,000; 25% | yes |
| D2 dividend and rent through a trust | 250,000 of 500,000; 25% | 250,000 of 500,000; 25% | yes |
| D3 dividend through a trust always counts | 100,000 of 100,000; 30% | 100,000 of 100,000; 30% | yes |
| D4 two trusts in a chain | 450,000 of 500,000; 30% | 450,000 of 500,000; 30% | yes |
| D5 chain with a mixed lower trust | 50,000 of 200,000; 25% | 50,000 of 200,000; 25% | yes |
| D7 each passive kind in a trust | 50,000 of 60,000; 30% | 50,000 of 60,000; 30% | yes |
| D9 the same trust reached twice | 75,000 of 100,000; 25% | 75,000 of 100,000; 25% | yes |
| D11 lender with interest through a trust | 90,000 of 100,000; 30% | 90,000 of 100,000; 30% | yes |
| D12 bucket company mixed | 700,000 of 1,000,000; 25% | 700,000 of 1,000,000; 25% | yes |
| D15 upper trust with two lower ones | 40,000 of 80,000; 25% | 40,000 of 80,000; 25% | yes |
| E2 taxed at 25 and franks at 30 | 300,000 of 400,000; 25%; franks at 30%, maximum 30,000 | 300,000 of 400,000; 25%; franks at 30%, maximum 30,000 | yes |
| E3 taxed at 30 and franks at 25 | 0 of 500,000; 30%; franks at 25%, maximum 20,000 | 0 of 500,000; 30%; franks at 25%, maximum 20,000 | yes |
| E4 new company | 100,000 of 100,000; 30%; franks at 25%, maximum 10,000 | 100,000 of 100,000; 30%; franks at 25%, maximum 10,000 | yes |
| E5 dormant last year | 900,000 of 1,000,000; 30%; franks at 25%, maximum 10,000 | 900,000 of 1,000,000; 30%; franks at 25%, maximum 10,000 | yes |
| E8 last year turnover exactly 50 million | 0 of 500,000; 25%; franks at 30%, maximum 3,000 | 0 of 500,000; 25%; franks at 30%, maximum 3,000 | yes |
| E10 statement over the maximum | 0 of 500,000; 25%; franks at 25%, maximum 25,000 | 0 of 500,000; 25%; franks at 25%, maximum 25,000 | yes |
| E11 statement under the maximum | 0 of 500,000; 25%; franks at 25%, maximum 25,000 | 0 of 500,000; 25%; franks at 25%, maximum 25,000 | yes |

## Where the checker was least sure

- **D3 and D12, dividends through a trust.** It took the file's reading. It noted that if the trustee is itself a company, its voting interest might make the dividend non-portfolio, and D3 would then be 25%. This is **question 1** for reviewers.
- **D11, a lender's interest through a trust.** It took the file's reading. The other gives 25%. This is **question 7**.
- **A7 and E5, nil income.** It read nil as no more than 80% of nil, as the file does. If no proportion can be worked out from nil income, A7 would be 30%, and E5 would frank at 30% with a maximum credit of 12,857. The ATO's ruling settles E5 (LCR 2019/5 paragraph 64). A7 is **question 4**.
- **B3, equipment hire.** It treated the fees as royalties. If they are for a service, for example with an operator, the rate is 25%. This is **question 2**.
- **Shares of trust income.** It shared them pro rata, noting that the Act gives no method. This is **question 5**.

## Limits of the check

- The checker was given short summaries of three definitions (non-portfolio dividend, royalty, corporate tax gross-up rate). It did not see s 334A.
- Some facts hinted at the answer, and the checker said so: that the trustee holds all the shares (D3), that a dividend was a finance share dividend (C5), and the royalty definition, which only one case uses (B3).
