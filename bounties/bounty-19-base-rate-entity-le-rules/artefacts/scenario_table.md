# Scenario table: `bre.le` version 1.0

Every expected answer was worked by hand from the Act, in the working column, before the file was run. "Result" is what the test runner said about every expectation in the scenario. Banksia Co and the trusts are fictional.

Unless the working says otherwise: income year 2025-26, aggregated turnover 2,000,000, every kind of income nil, not a lender. In groups F to O, other assessable income is 500,000.

| Scenario | Working | Expected | Result |
|---|---|---|---|
| A1 trading company | All trading income. Nil passive. Turnover 2000000. 25%. | passive 0 of 500,000; tax rate 25% | 12 of 12 pass |
| A2 exactly 80 per cent | Rent 800000 of 1000000 = 80% exactly. "No more than 80%" (s 23AA(a)) is met. 25%. | passive 800,000 of 1,000,000; tax rate 25% | 12 of 12 pass |
| A3 one dollar over 80 per cent | Rent 800001 of 1000001: 80% of the total is 800000.8, so the test fails. 30%. | passive 800,001 of 1,000,001; tax rate 30% | 11 of 11 pass |
| A4 turnover one dollar under | 49999999 is less than 50 million (s 23AA(b)). 25%. | passive 0 of 9,000,000; tax rate 25% | 12 of 12 pass |
| A5 turnover exactly 50 million | Not "less than" 50 million. 30%. | passive 0 of 9,000,000; tax rate 30% | 12 of 12 pass |
| A6 both tests failed | All rent, turnover 60 million. Both reasons are given. 30%. | passive 1,000,000 of 1,000,000; tax rate 30% | 12 of 12 pass |
| A7 nil assessable income | No income at all. Passive income nil is no more than 80% of nil (LCR 2019/5 paragraph 64, there for the previous year). 25%. Open question 4. | passive 0 of 0; tax rate 25% | 12 of 12 pass |
| A8 business of renting | A company whose business is letting property. Rent is passive all the same. 30%. | passive 600,000 of 600,000; tax rate 30% | 12 of 12 pass |
| A9 first year encoded | Income year 2022, the first at 25%. | passive 0 of 500,000; tax rate 25% | 12 of 12 pass |
| A10 last year encoded | Income year 2027. | passive 0 of 500,000; tax rate 25% | 12 of 12 pass |
| B1 interest | 90000 of 100000 is passive (s 23AB(1)(d)). 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B2 royalties | 90000 of 100000 is passive (s 23AB(1)(d)). 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B3 equipment hire | 90000 of 100000 is passive (a royalty as defined, s 23AB(1)(d); LCR 2019/5 paragraph 14). 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B4 rent | 90000 of 100000 is passive (s 23AB(1)(d)). 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B5 qualifying security gain | 90000 of 100000 is passive (s 23AB(1)(e)). 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B6 net capital gain | 90000 of 100000 is passive (s 23AB(1)(f)). 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B7 non-share dividend | 90000 of 100000 is passive (s 23AB(1)(c)). 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B8 streamed franked dividend | 90000 of 100000 is passive (s 23AB(1)(g); LCR 2019/5 paragraph 20). 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B9 lender interest | The company is a lender covered by s 23AB(2)(a), so its interest is not passive. It is still assessable income. Nil of 100000. 25%. | passive 0 of 100,000; tax rate 25% | 12 of 12 pass |
| B10 lender with rent | The exclusion reaches interest only. Rent 85000 of 100000 is passive: 85%. 30%. | passive 85,000 of 100,000; tax rate 30% | 12 of 12 pass |
| B11 one of everything | Each of the eight kinds 10000, other 20000: 80000 of 100000 = 80%. 25%. | passive 80,000 of 100,000; tax rate 25% | 12 of 12 pass |
| B12 sale of business premises | Trading income 100000 and a net capital gain of 900000 on the premises. The gain is passive even though the asset was used in the business. 90%. 30%. | passive 900,000 of 1,000,000; tax rate 30% | 12 of 12 pass |
| C1 portfolio dividend | 70000 cash + 30000 credit = 100000, from a payer in which it holds 5% of the votes. Passive. Other 20000. 100000 of 120000 = 83.3%. 30%. | passive 100,000 of 120,000; tax rate 30% | 11 of 11 pass |
| C2 non-portfolio dividend | As C1, but 60% of the votes. The dividend and its credit are left out of passive income and stay in assessable income. Nil of 120000. 25%. | passive 0 of 120,000; tax rate 25% | 12 of 12 pass |
| C3 voting interest exactly 10 per cent | "At least 10%" is met. Not passive. | passive 0 of 120,000; tax rate 25% | 12 of 12 pass |
| C4 voting interest just under 10 per cent | 9.99% is not enough. Passive. | passive 100,000 of 120,000; tax rate 30% | 11 of 11 pass |
| C5 finance share dividend | 60% of the votes, but a finance share dividend that s 317 leaves out of "non-portfolio dividend". Passive. | passive 100,000 of 120,000; tax rate 30% | 11 of 11 pass |
| C6 unfranked portfolio dividend | 90000 cash, no credit, 2% of the votes. 90000 of 100000 = 90%. 30%. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| C7 the credit tips the test | Cash 70000, credit 30000, 5%. Other 24000. With the credit: 100000 of 124000 = 80.65%, over. Cash alone would be 70000 of 94000 = 74.5%. 30%. | passive 100,000 of 124,000; tax rate 30% | 11 of 11 pass |
| C8 two dividends one of each | Subsidiary dividend 140000 + 60000 (100% of the votes): not passive. Listed shares 70000 + 30000 (1%): passive. 100000 of 300000 = 33.3%. 25%. | passive 100,000 of 300,000; tax rate 25% | 11 of 11 pass |
| C9 two equal dividends | Two separate dividends of 70000 + 30000, both 1%. Both count: 200000 of 240000 = 83.3%. 30%. | passive 200,000 of 240,000; tax rate 30% | 11 of 11 pass |
| C10 pure holding company | Only a dividend of 700000 + 300000 from a wholly owned company. Nil passive. 25%. | passive 0 of 1,000,000; tax rate 25% | 12 of 12 pass |
| C11 credit at the most allowed | A credit of exactly three sevenths is accepted. | passive 10,000 of 10,000; tax rate 30% | 12 of 12 pass |
| C12 nil dividend and nil votes | Nil cash, nil credit and nil votes are accepted. Nothing is added. | passive 0 of 500; tax rate 25% | 12 of 12 pass |
| C13 credit within the rounding margin | Cash 2, credit 1. Three sevenths of 2 is 0.86; 1 is 14 cents over, the most allowed for rounding. 3 of 3 passive. 30%. | passive 3 of 3; tax rate 30% | 12 of 12 pass |
| D1 half share of a mixed trust | LCR 2019/5 example 1.1: rent 800000, fees 200000. A half share is 500000, of which 800000/1000000 is passive: 400000, exactly 80%. 25%. | passive 400,000 of 500,000; tax rate 25% | 12 of 12 pass |
| D2 dividend and rent through a trust | LCR 2019/5 example 1.2: business 500000, unfranked dividend 300000, rent 200000. Half share 500000, half of it passive: 250000. 50%. 25%. | passive 250,000 of 500,000; tax rate 25% | 12 of 12 pass |
| D3 dividend through a trust always counts | The trust holds all the shares in the payer and receives only its dividends. Paid to the trust, not to a company, so never non-portfolio (LCR 2019/5 paragraph 37). 100%. 30%. Open question 1. | passive 100,000 of 100,000; tax rate 30% | 12 of 12 pass |
| D4 two trusts in a chain | LCR 2019/5 example 1.5: the lower trust has rent 900000, all of which goes to the upper one, which adds trading 100000. 90% passive. Half share 500000: 450000 passive. 30%. | passive 450,000 of 500,000; tax rate 30% | 12 of 12 pass |
| D5 chain with a mixed lower trust | Lower trust: rent 300000, trading 100000 (75% passive). Upper gets 200000 of it, so 150000 passive, and adds interest 50000 and trading 150000. Upper: 200000 passive of 400000. Company share 100000: 50000 passive. Own trading 100000. 25%. 25%. | passive 50,000 of 200,000; tax rate 25% | 12 of 12 pass |
| D6 after expenses | LCR 2019/5 example 1.6: net rent 285000 and net trading 665000 after expenses are allocated. Whole share 950000. 285000 = 30%. 25%. | passive 285,000 of 950,000; tax rate 25% | 12 of 12 pass |
| D7 each passive kind in a trust | Interest, royalties, rent, qualifying security gains and dividends, 100000 each, and 100000 trading. 5/6 passive. Share 60000: 50000 passive = 83.3%. 30%. | passive 50,000 of 60,000; tax rate 30% | 11 of 11 pass |
| D8 two trusts side by side | Fig: rent only, share 40000. Gum: trading only, share 40000, and trading 20000 of its own. 40000 of 100000 = 40%. 25%. | passive 40,000 of 100,000; tax rate 25% | 12 of 12 pass |
| D9 the same trust reached twice | The company has 50000 of Gum directly and 25000 through Fig, whose only income is its 50000 share of Gum. Gum is all rent. 75000 passive of 100000 = 75%. 25%. | passive 75,000 of 100,000; tax rate 25% | 12 of 12 pass |
| D10 capital gain through a trust | The trust's trading income is 100000. Its capital gain is entered in the company's own net capital gain, 300000 (Subdivision 115-C). 300000 of 400000 = 75%. 25%. | passive 300,000 of 400,000; tax rate 25% | 12 of 12 pass |
| D11 lender with interest through a trust | The company is a lender. Its share of a trust's interest is still referable to the trust's interest, which is passive in the trust. 90000 of 100000. 30%. Open question 7. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| D12 bucket company mixed | Trust: franked dividends 700000 with credits, trading 300000. Share 500000: 350000 passive. Own capital gain 350000 and trading 150000. 700000 of 1000000 = 70%. 25%. | passive 700,000 of 1,000,000; tax rate 25% | 12 of 12 pass |
| D13 share of nil | A trust with rent, and the company's share is nil. Nothing is added. | passive 0 of 50,000; tax rate 25% | 12 of 12 pass |
| D14 two equal shares | Equal shares of 30000 in two rent trusts both count: 60000 of 75000 = 80%. 25%. | passive 60,000 of 75,000; tax rate 25% | 12 of 12 pass |
| D15 upper trust with two lower ones | Fig's income is 40000 from Gum (all rent) and 40000 from Hakea (all trading). Half passive. Share 80000: 40000 passive. 50%. 25%. | passive 40,000 of 80,000; tax rate 25% | 12 of 12 pass |
| D16 two lower trusts with equal rent | As D15 but both lower trusts are all rent. 80000 of 80000. 30%. | passive 80,000 of 80,000; tax rate 30% | 12 of 12 pass |
| D17 thirds that make exactly 80 per cent | Two rent-and-trading trusts. Shares 100 of 300 with 200 rent, and 100 of 300 with 100 rent: 66.67 + 33.33 = 100 passive. Own trading 25 and interest 400. Total 625, passive 500 = 80% exactly. 25%. | passive 500 of 625; tax rate 25% | 12 of 12 pass |
| D18 trustee gives the company only trading profit | Trust: rent 900000, trading 100000. By resolution the company takes 100000 of trading profit. The share still carries the mix of the whole: 90000 passive (LCR 2019/5 paragraph 30). 30%. Open question 5. | passive 90,000 of 100,000; tax rate 30% | 12 of 12 pass |
| D19 nil amounts inside a trust | Rent nil and a nil share of a lower trust are accepted. Nil passive. | passive 0 of 500; tax rate 25% | 12 of 12 pass |
| E1 same rate both years | This year 25%. Last year 10% passive, turnover 2 million: franks at 25%. 75000 / 3 = 25000. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 25,000 | 12 of 12 pass |
| E2 taxed at 25 and franks at 30 | LCR 2019/5 example 2.4 at current rates. This year 75% passive, turnover 46 million: 25%. Last year 82%, 48 million: franks at 30%. 70000 x 3/7 = 30000. | passive 300,000 of 400,000; tax rate 25%; franks at 30%; maximum credit 30,000 | 12 of 12 pass |
| E3 taxed at 30 and franks at 25 | LCR 2019/5 example 2.3 at current amounts. Turnover 52 million this year: 30%. Last year 48 million and 55% passive: franks at 25%. 60000 / 3 = 20000. | passive 0 of 500,000; tax rate 30%; franks at 25%; maximum credit 20,000 | 12 of 12 pass |
| E4 new company | Did not exist last year. All rent, so taxed at 30%, but franks at 25% (s 995-1(1) paragraph (b)). 30000 / 3 = 10000. | passive 100,000 of 100,000; tax rate 30%; franks at 25%; maximum credit 10,000 | 12 of 12 pass |
| E5 dormant last year | LCR 2019/5 example 2.2. Existed, nil income, nil turnover. Nil is no more than 80% of nil: 25%. 900000 rent of 1000000 this year: taxed at 30%. 30000 / 3 = 10000. | passive 900,000 of 1,000,000; tax rate 30%; franks at 25%; maximum credit 10,000 | 12 of 12 pass |
| E6 last year exactly 80 per cent | 800000 of 1000000: met. 25%. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 1,000 | 12 of 12 pass |
| E7 last year just over 80 per cent | 800001 of 1000000: not met. 30%. 7000 x 3/7 = 3000. | passive 0 of 500,000; tax rate 25%; franks at 30%; maximum credit 3,000 | 12 of 12 pass |
| E8 last year turnover exactly 50 million | Not less than 50 million. 30%. | passive 0 of 500,000; tax rate 25%; franks at 30%; maximum credit 3,000 | 12 of 12 pass |
| E9 last year turnover one dollar under | 49999999. 25%. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 1,000 | 12 of 12 pass |
| E10 statement over the maximum | Franks at 25%: the most on 75000 is 25000. The statement shows 32000. Credit 25000. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 25,000, credit 25,000 | 12 of 12 pass |
| E11 statement under the maximum | Partly franked: 10000 of a possible 25000. Credit 10000. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 25,000, credit 10,000 | 12 of 12 pass |
| E12 statement at the maximum | 25000 of 25000. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 25,000, credit 25,000 | 12 of 12 pass |
| E13 two distributions | Same rate for the year. 75000 gives 25000; 30000 gives 10000. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 25,000; maximum credit 10,000 | 12 of 12 pass |
| E14 credit nil | An unfranked distribution. The most is 25000; the credit is nil. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 25,000, credit 0 | 12 of 12 pass |
| E15 franking facts without a distribution | Last year's figures are stated and no distribution is. The rate is still given. | passive 0 of 500,000; tax rate 25%; franks at 25% | 12 of 12 pass |
| E16 last year all assessable income passive | Passive equal to assessable is accepted. 100%: 30%. | passive 0 of 500,000; tax rate 25%; franks at 30%; maximum credit 3,000 | 12 of 12 pass |
| E17 nil distribution | A distribution of nil has a maximum credit of nil. | passive 0 of 500,000; tax rate 25%; franks at 25%; maximum credit 0 | 12 of 12 pass |
| P1 ATO example Happy Feet | Trading 100000, interest 4000: 3.8% passive. ATO: 25%. | passive 4,000 of 104,000; tax rate 25% | 11 of 11 pass |
| P2 ATO example Coffee and Cake | Trading 500000, and 200000 from a trust whose income is rent: 28.6%. ATO: 25%. | passive 200,000 of 700,000; tax rate 25% | 11 of 11 pass |
| P3 ATO example Best Equity | Interest 1 million, dividends 4 million: 100%. ATO: 30%. We assumed under 10% of the votes and no franking credits. | passive 5,000,000 of 5,000,000; tax rate 30% | 12 of 12 pass |
| P4 ATO example SoftDev | Trading 150000, net capital gain 850000: 85%. ATO: 30%. | passive 850,000 of 1,000,000; tax rate 30% | 12 of 12 pass |
| P5 ATO example Hats 4 Cats | Aggregated turnover 170 million with an affiliate. ATO: 30%. The income figure is ours. | passive 0 of 1,000,000; tax rate 30% | 12 of 12 pass |
| F1 a life insurance company | Outside the file. | refuses: life insurance company under section 23A not encoded | 12 of 12 pass |
| F2 an RSA provider | Outside the file. | refuses: RSA provider under subsection 23(3) not encoded | 12 of 12 pass |
| F3 pooled development fund | Outside the file. | refuses: pooled development fund under subsections 23(4) and (5) not encoded | 12 of 12 pass |
| F4 a non-profit company | Outside the file. | refuses: non-profit company under subsection 23(6) not encoded | 12 of 12 pass |
| F5 a recognised medium credit union | Outside the file. | refuses: recognised medium credit union under subsection 23(7) not encoded | 12 of 12 pass |
| F6 taxed | Outside the file. | refuses: company in the capacity of a trustee outside section 23 | 12 of 12 pass |
| F7 a corporate limited partnership or public trading trust | Outside the file. | refuses: corporate limited partnership or public trading trust not encoded | 12 of 12 pass |
| F8 a subsidiary member of a consolidated group | Outside the file. | refuses: subsidiary member of a consolidated group not encoded | 12 of 12 pass |
| F9 year 2021 | The year before the first encoded. | refuses: income year before 2022 not encoded | 12 of 12 pass |
| F10 year 2028 | The year after the last encoded. | refuses: income year after 2027 not encoded | 12 of 12 pass |
| F11 two income years | See the expected answer. | refuses: more than one income year stated | 12 of 12 pass |
| G1 negative aggregated turnover | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H1 two amounts for aggregated turnover | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G2 negative other assessable income | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H2 two amounts for other assessable income | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G3 negative interest | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H3 two amounts for interest | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G4 negative royalties | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H4 two amounts for royalties | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G5 negative equipment hire fees | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H5 two amounts for equipment hire fees | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G6 negative rent | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H6 two amounts for rent | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G7 negative qualifying security gains | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H7 two amounts for qualifying security gains | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G8 negative net capital gain | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H8 two amounts for net capital gain | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G9 negative non-share dividends | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H9 two amounts for non-share dividends | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G10 negative streamed dividends | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H10 two amounts for streamed dividends | Two different amounts are refused, not added. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G11 negative previous year aggregated turnover | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H11 two amounts for previous year aggregated turnover | Two different amounts. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G12 negative previous year assessable income | A negative amount is refused. | refuses: negative amount stated, previous year passive income exceeds previous year assessable income | 12 of 12 pass |
| H12 two amounts for previous year assessable income | Two different amounts. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| G13 negative previous year passive income | A negative amount is refused. | refuses: negative amount stated | 12 of 12 pass |
| H13 two amounts for previous year passive income | Two different amounts. | refuses: two different amounts stated for the same input | 12 of 12 pass |
| I1 lender and not a lender | See the expected answer. | refuses: contradictory lender or licensee status stated | 12 of 12 pass |
| I2 existed and did not exist | The figures for last year are asked for as well. | refuses: stated as existing and as not existing in the previous income year; for franking, asks for: previous year aggregated turnover, previous year assessable income, previous year passive income | 12 of 12 pass |
| I3 no last year but previous year aggregated turnover | A company that did not exist has no figures for last year. | refuses: previous year figures stated for a company that did not exist then | 12 of 12 pass |
| I4 no last year but previous year assessable income | A company that did not exist has no figures for last year. | refuses: previous year figures stated for a company that did not exist then | 12 of 12 pass |
| I5 no last year but previous year passive income | A company that did not exist has no figures for last year. | refuses: previous year figures stated for a company that did not exist then | 12 of 12 pass |
| I6 last year passive above assessable | 1000001 of 1000000. | refuses: previous year passive income exceeds previous year assessable income | 12 of 12 pass |
| J1 dividend cash below nil | See the expected answer. | refuses: negative dividend figure stated, dividend franking credit above the 30 per cent maximum | 12 of 12 pass |
| J2 dividend credit below nil | See the expected answer. | refuses: negative dividend figure stated | 12 of 12 pass |
| J3 dividend votes below nil | See the expected answer. | refuses: voting interest outside 0 to 100 per cent | 12 of 12 pass |
| J4 dividend votes above 100 | See the expected answer. | refuses: voting interest outside 0 to 100 per cent | 12 of 12 pass |
| J5 dividend credit above three sevenths | See the expected answer. | refuses: dividend franking credit above the 30 per cent maximum | 12 of 12 pass |
| J10 credit just over the rounding margin | Cash 4, credit 2. Three sevenths of 4 is 1.71; 2 is 29 cents over. | refuses: dividend franking credit above the 30 per cent maximum | 12 of 12 pass |
| J6 two cash amounts | See the expected answer. | refuses: two different figures stated for the same dividend | 12 of 12 pass |
| J7 two credits | See the expected answer. | refuses: two different figures stated for the same dividend | 12 of 12 pass |
| J8 two voting interests | See the expected answer. | refuses: two different figures stated for the same dividend | 12 of 12 pass |
| J9 finance share both ways | See the expected answer. | refuses: contradictory finance share status stated | 12 of 12 pass |
| K1 trust with a loss | The trust's net income is a loss of 100. There is no share to test. | refuses: trust or partnership without positive net income, trust or partnership with a loss in one kind of income, share exceeds the net income of the trust or partnership | 12 of 12 pass |
| K2 trust with nil net income | See the expected answer. | refuses: trust or partnership without positive net income | 12 of 12 pass |
| K3 rental loss inside a profitable trust | Trading 1100, rental loss 100. Total 1000. Open question 3. | refuses: trust or partnership with a loss in one kind of income | 12 of 12 pass |
| K4 kinds do not add up | Rent 900 of a stated 1000: 100 is unexplained. | refuses: trust or partnership net income by kind not adding up | 12 of 12 pass |
| K4e kinds come to two dollars too little | Rent 998 of a stated 1000. | refuses: trust or partnership net income by kind not adding up | 12 of 12 pass |
| K4b kinds come to too much | Rent 1002 of a stated 1000. | refuses: trust or partnership net income by kind not adding up | 12 of 12 pass |
| K4c rounding of a dollar down | Rent 999 of a stated 1000: within a dollar. 500 x 999/1000 = 499.5 passive. 25%. | passive 499.5 of 500,500; tax rate 25% | 11 of 11 pass |
| K4d rounding of a dollar up | Trading 1001 of a stated 1000: within a dollar. Nil passive. | passive 0 of 500,500; tax rate 25% | 12 of 12 pass |
| K5 unlisted kind | Capital gains belong in the company's own net capital gain. | refuses: trust or partnership with an unlisted kind of net income | 12 of 12 pass |
| K6 two total net incomes | See the expected answer. | refuses: two different figures stated for the same trust or partnership, trust or partnership net income by kind not adding up | 12 of 12 pass |
| K7 two rents | See the expected answer. | refuses: two different figures stated for the same trust or partnership, trust or partnership net income by kind not adding up | 12 of 12 pass |
| K8 two shares | See the expected answer. | refuses: two different figures stated for the same trust or partnership | 12 of 12 pass |
| K9 two shares held by a trust | See the expected answer. | refuses: two different figures stated for the same trust or partnership, trust or partnership net income by kind not adding up | 12 of 12 pass |
| K10 negative share | See the expected answer. | refuses: negative share of net income stated | 12 of 12 pass |
| K11 negative share held by a trust | Fig: trading 1001 less 1. | refuses: negative share of net income stated | 12 of 12 pass |
| K12 share above the net income | See the expected answer. | refuses: share exceeds the net income of the trust or partnership | 12 of 12 pass |
| K13 lower share above the net income | See the expected answer. | refuses: share exceeds the net income of the trust or partnership | 12 of 12 pass |
| K14 three levels | See the expected answer. | refuses: more than two levels of trusts or partnerships not encoded | 12 of 12 pass |
| K15 lower trust with a loss in one kind | The checks reach the lower trust. | refuses: trust or partnership with a loss in one kind of income | 12 of 12 pass |
| M1 negative distribution | See the expected answer. | refuses: negative distribution figure stated | 12 of 12 pass |
| M2 negative credit on the statement | See the expected answer. | refuses: negative distribution figure stated | 12 of 12 pass |
| M3 two distribution amounts | See the expected answer. | refuses: two different figures stated for the same distribution | 12 of 12 pass |
| M4 two credits on the statement | See the expected answer. | refuses: two different figures stated for the same distribution | 12 of 12 pass |
| N1 exclusions not confirmed | The preparer has not confirmed that none of the exclusions applies. | asks for: confirmation that none of the header exclusions applies | 12 of 12 pass |
| N2 aggregated turnover not stated | Not stated is not the same as nil. | asks for: aggregated turnover | 12 of 12 pass |
| N3 other assessable income not stated | Not stated is not the same as nil. | asks for: other assessable income | 12 of 12 pass |
| N4 interest not stated | Not stated is not the same as nil. | asks for: interest | 12 of 12 pass |
| N5 royalties not stated | Not stated is not the same as nil. | asks for: royalties | 12 of 12 pass |
| N6 equipment hire fees not stated | Not stated is not the same as nil. | asks for: equipment hire fees | 12 of 12 pass |
| N7 rent not stated | Not stated is not the same as nil. | asks for: rent | 12 of 12 pass |
| N8 qualifying security gains not stated | Not stated is not the same as nil. | asks for: qualifying security gains | 12 of 12 pass |
| N9 net capital gain not stated | Not stated is not the same as nil. | asks for: net capital gain | 12 of 12 pass |
| N10 non-share dividends not stated | Not stated is not the same as nil. | asks for: non-share dividends | 12 of 12 pass |
| N11 streamed dividends not stated | Not stated is not the same as nil. | asks for: streamed dividends | 12 of 12 pass |
| N12 lender status not stated | Asked for even where interest is nil. | asks for: lender or licensee status | 12 of 12 pass |
| N13 lists not confirmed | See the expected answer. | asks for: confirmation that all dividends and trust and partnership shares have been stated | 12 of 12 pass |
| N14 no income year | See the expected answer. | asks for: income year | 12 of 12 pass |
| N15 dividend without an amount | See the expected answer. | asks for: cash amount of a dividend | 12 of 12 pass |
| N16 dividend without a credit | See the expected answer. | asks for: franking credit on a dividend | 12 of 12 pass |
| N17 dividend without a voting interest | See the expected answer. | asks for: voting interest in the payer of a dividend | 12 of 12 pass |
| N18 finance share status not stated | Needed at 10% or more. | asks for: finance share status of a dividend | 12 of 12 pass |
| N19 trust without total net income | See the expected answer. | asks for: total net income of a trust or partnership | 12 of 12 pass |
| N20 trust not linked to the company | Fig's income is stated but nobody's share in it. | asks for: share held in a trust or partnership | 12 of 12 pass |
| N21 dividend without a recipient | An amount is stated but not who received it. | asks for: recipient of a dividend | 12 of 12 pass |
| O1 distribution without an amount | The tax rate is still given. Only the franking answer waits. | passive 0 of 500,000; tax rate 25%; for franking, asks for: amount of a distribution | 12 of 12 pass |
| O2 previous existence not stated | See the expected answer. | passive 0 of 500,000; tax rate 25%; for franking, asks for: existence in the previous income year | 12 of 12 pass |
| O3 no figures for last year | Existed last year; all three figures are asked for. | passive 0 of 500,000; tax rate 25%; for franking, asks for: previous year aggregated turnover, previous year assessable income, previous year passive income | 12 of 12 pass |
| O4 previous year aggregated turnover not stated | See the expected answer. | passive 0 of 500,000; tax rate 25%; for franking, asks for: previous year aggregated turnover | 12 of 12 pass |
| O5 previous year assessable income not stated | See the expected answer. | passive 0 of 500,000; tax rate 25%; for franking, asks for: previous year assessable income | 12 of 12 pass |
| O6 previous year passive income not stated | See the expected answer. | passive 0 of 500,000; tax rate 25%; for franking, asks for: previous year passive income | 12 of 12 pass |
| O8 distribution without a payer | See the expected answer. | passive 0 of 500,000; tax rate 25%; for franking, asks for: payer of a distribution | 12 of 12 pass |
| N22 dividend with only a credit | See the expected answer. | asks for: recipient of a dividend | 12 of 12 pass |
| N23 dividend with only a voting interest | See the expected answer. | asks for: recipient of a dividend | 12 of 12 pass |
| N24 trust with only a kind of income | See the expected answer. | asks for: share held in a trust or partnership | 12 of 12 pass |
| O9 franking without an income year | Both the tax rate and the franking rate wait. | asks for: income year; for franking, asks for: income year | 12 of 12 pass |
| O10 franking without the confirmation | Both wait. | asks for: confirmation that none of the header exclusions applies; for franking, asks for: confirmation that none of the header exclusions applies | 12 of 12 pass |
| O11 last year turnover alone | A figure for last year is stated, so franking is asked about. | passive 0 of 500,000; tax rate 25%; for franking, asks for: existence in the previous income year | 12 of 12 pass |
| O12 new company and nothing about the distribution | The rate for a new company needs no figures. The distribution needs its amount. | passive 0 of 500,000; tax rate 25%; for franking, asks for: amount of a distribution | 12 of 12 pass |
| N25 trust with only a total | See the expected answer. | asks for: share held in a trust or partnership | 12 of 12 pass |
| O13 existed last year and nothing more | Saying so is enough to ask about franking. | passive 0 of 500,000; tax rate 25%; for franking, asks for: previous year aggregated turnover, previous year assessable income, previous year passive income | 12 of 12 pass |
| O14 did not exist and no confirmation | Both wait. | asks for: confirmation that none of the header exclusions applies; for franking, asks for: confirmation that none of the header exclusions applies | 12 of 12 pass |
| O7 franking without this year's income | This year's rent is not stated, so the tax rate waits. The franking rate rests on last year's figures and is given. | franks at 25%; maximum credit 25,000; asks for: rent | 12 of 12 pass |
