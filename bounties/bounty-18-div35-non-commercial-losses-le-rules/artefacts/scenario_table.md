# Scenario table: `div35.le` version 1.0

Every expected answer was worked by hand from the Act, in the working column, before the file was run. "Result" is what the test runner said about every expectation in the scenario. The taxpayer, Mara, and her craft stall are fictional.

Unless the working says otherwise: income 12,000, deductions 20,000, no deferred loss, other assessable income 80,000, other deductions 2,000, everything else nil, no test satisfied, discretion not exercised, income year 2025-26.

| Scenario | Working | Expected | Result |
|---|---|---|---|
| A1 simple deferral | Income 12000, deductions 20000. No test satisfied. Excess 8000 deferred (s 35-10(2)); 12000 deductible. Income requirement 80000 - 2000 = 78000 (the excess is disregarded). Taxable income 80000 + 12000 - 2000 - 12000 = 78000. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| A2 income test at the line | Income exactly 20000, deductions 26000. "At least $20,000" is satisfied (s 35-30(a)). All 26000 deductible. Taxable 80000 + 20000 - 2000 - 26000 = 72000. | deductible 26,000; deferred 0; taxable income 72,000 | 11 of 11 pass |
| A3 income test one dollar short | Income 19999: not satisfied. Excess 26000 - 19999 = 6001 deferred. | deductible 19,999; deferred 6,001; taxable income 78,000 | 11 of 11 pass |
| A4 profit year | Income 30000, deductions 10000, nothing deferred. No excess, so the rule cannot matter and no facts about the tests are needed. Taxable 80000 + 30000 - 2000 - 10000 = 98000. Income requirement 98000 (the activity's profit counts). | deductible 10,000; deferred 0; taxable income 98,000 | 11 of 11 pass |
| A5 no income at all | Income nil, deductions 7000: the excess is the whole 7000 ("assessable income (if any)", s 35-10(2)). Taxable 80000 - 2000 = 78000. | deductible 0; deferred 7,000; taxable income 78,000 | 11 of 11 pass |
| A6 break even | Income 15000, deductions 15000: they do not exceed, so nothing is deferred. Taxable 80000 + 15000 - 2000 - 15000 = 78000. | deductible 15,000; deferred 0; taxable income 78,000 | 11 of 11 pass |
| B1 chain year 1 | Year 1 of 4. Income 9000, deductions 11500. Excess 2500 deferred. | deductible 9,000; deferred 2,500; taxable income 70,000 | 11 of 11 pass |
| B2 chain year 2 | Year 2. Income 13000, deductions 14000 plus 2500 deferred = 16500. Excess 3500. | deductible 13,000; deferred 3,500; taxable income 70,000 | 11 of 11 pass |
| B3 chain year 3 profit but no test | Year 3. Income 17000, deductions 15000: a profit of 2000, but 3500 is brought in. 15000 + 3500 = 18500; allowed to 17000; 1500 deferred again. | deductible 17,000; deferred 1,500; taxable income 70,000 | 11 of 11 pass |
| B4 chain year 4 test passed | Year 4. Income 21000 satisfies s 35-30. Deductions 24000 + 1500 = 25500, all deductible (s 35-10(1)). Profit years before: 1 (year 3). Taxable 70000 + 21000 - 25500 = 65500. Open question 1. | deductible 25,500; deferred 0; taxable income 65,500 | 11 of 11 pass |
| B5 the Act example | The example under s 35-10(2), second year: income 9000, deductions 10000, excess brought in 2000. Carried over 3000 (1000 for the year plus 2000). The Act gives the figures; the other income is ours. | deductible 9,000; deferred 3,000; taxable income 60,000 | 11 of 11 pass |
| B6 deferred loss fully absorbed | Income 18000, deductions 10000, 5000 brought in: 15000 does not exceed 18000. All 15000 deductible. Taxable 80000 + 18000 - 2000 - 15000 = 81000. | deductible 15,000; deferred 0; taxable income 81,000 | 11 of 11 pass |
| C1 requirement at the line | Other income 251000 less 2000, fringe benefits 1000: 250000 exactly. "Less than $250,000" is not met, so the assessable income test does not help. Income 25000, deductions 31000: 6000 deferred. Taxable 251000 + 25000 - 2000 - 25000 = 249000. | deductible 25,000; deferred 6,000; taxable income 249,000 | 11 of 11 pass |
| C2 requirement one dollar under | As C1 with other income 250999: the figure is 249999, which is met. Taxable 250999 + 25000 - 2000 - 31000 = 242999. | deductible 31,000; deferred 0; taxable income 242,999 | 11 of 11 pass |
| C3 requirement all four parts | Taxable income 200000 - 2000 = 198000, fringe benefits 20000, super 15000, investment losses 17000. 198000 + 20000 + 15000 + 17000 = 250000: not met. | deductible 25,000; deferred 6,000; taxable income 198,000 | 11 of 11 pass |
| C4 excess disregarded | Other income 251000 less 2000 = 249000. If the activity's 6000 loss counted the figure would be 243000; it is disregarded, so the figure is 249000. Met. Taxable 251000 + 25000 - 2000 - 31000 = 243000. | deductible 31,000; deferred 0; taxable income 243,000 | 11 of 11 pass |
| C5 FHSS amount disregarded | Other income 262000 includes a 12000 FHSS released amount. 262000 - 2000 - 12000 = 248000: met (s 35-10(2E)(a)). It stays in taxable income: 262000 + 25000 - 2000 - 31000 = 254000. | deductible 31,000; deferred 0; taxable income 254,000 | 11 of 11 pass |
| C6 taxable income not below nil | Other income 10000, other deductions 60000: taxable income is nil, not -50000 (s 4-15). Figure 0 + 251000 fringe benefits = 251000: not met. Taxable 10000 + 25000 - 60000 - 25000 is below nil: 0. | deductible 25,000; deferred 6,000; taxable income 0 | 11 of 11 pass |
| C7 earlier tax losses reduce the figure | Other income 260000 less 2000 less Division 36 losses 20000 = 238000: met. Taxable income before those losses 260000 + 25000 - 2000 - 31000 = 252000. | deductible 31,000; deferred 0; taxable income 252,000 | 11 of 11 pass |
| C8 high income and a deferred loss in a profit year | Income 40000, deductions 25000, 30000 brought in: 55000 exceeds 40000 by 15000. Other income 300000 - 2000 = 298000: not met. Allowed 40000; 15000 deferred. Taxable 300000 + 40000 - 2000 - 40000 = 298000. | deductible 40,000; deferred 15,000; taxable income 298,000 | 11 of 11 pass |
| D1 three earlier profit years | A loss this year, but profits in 3 of the 4 years before: 3 of the past 5 (s 35-35(1)). All 20000 deductible. Taxable 80000 + 12000 - 2000 - 20000 = 70000. | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| D2 two earlier profit years | A loss this year and 2 earlier profits: only 2 of 5. Not satisfied. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| D3 third profit year | Income 12000, deductions 9000: a profit before the 7000 brought in (s 35-35(1) leaves deferred losses out). With 2 earlier profits, 3 of 5. All 16000 deductible. Taxable 80000 + 12000 - 2000 - 16000 = 74000. | deductible 16,000; deferred 0; taxable income 74,000 | 11 of 11 pass |
| D4 break even not a profit | Income 12000, deductions 12000, 3000 brought in. "Less than" is not met, so this year is not a profit year: 2 of 5. 3000 deferred again. | deductible 12,000; deferred 3,000; taxable income 78,000 | 11 of 11 pass |
| E1 real property at the line | Workshop with reduced cost base 500000 used wholly in the activity: satisfied (s 35-40(1)). | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| E2 real property one dollar short | Reduced cost base 499999 and market value 450000: the higher is 499999. Not satisfied. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| E3 higher market value | Reduced cost base 300000, market value 620000: 620000 may be used (s 35-40(2)). | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| E4 partly private use | Market value 900000, half used in the activity: 450000 (s 35-50). Not satisfied. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| E5 private dwelling not counted | A home worth 950000 used mainly for private purposes is not counted, even for the part used in the activity (s 35-40(4)(a)). | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| E6 tenant fixture not counted | Fixtures owned as a tenant are not counted (s 35-40(4)(b)). | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| E7 two properties of equal value | Two properties of 250000 each: 500000. Equal values must both be counted. | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| F1 other assets at the line | Kiln written down to 60000 and stock of 40000: 100000. Satisfied (s 35-45(1)). | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| F2 other assets one dollar short | 60000 + 39999 = 99999. Not satisfied. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| F3 car not counted | Kiln 60000; van 45000 is a car or similar vehicle and is not counted (s 35-45(4)(b)). 60000: not satisfied. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| F4 lease and trade mark counted | Leased press 55000 (future payments less interest) and trade mark 45000 (reduced cost base): 100000 (s 35-45(2), items 3 and 4). Satisfied. | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| F5 real property not counted as other asset | Workshop 350000 and kiln 60000. The workshop falls short of s 35-40 and is not counted under s 35-45 (s 35-45(4)(a)). Neither test is satisfied. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| F6 other asset partly private | Kiln written down to 130000, 75 per cent used in the activity: 97500 (s 35-50). Not satisfied. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| F7 two other assets of equal value | Two kilns of 50000 each: 100000. Equal values must both be counted. | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| F8 test passed but income requirement failed | Stock of 104000 satisfies s 35-45. Other income 246000 plus super 5000 = 251000: the income requirement is not met. Income 18000, deductions 30000: 12000 deferred. | deductible 18,000; deferred 12,000; taxable income 246,000 | 11 of 11 pass |
| G1 primary production exception | Other income 39999 is less than 40000: the rule does not apply (s 35-10(4)). Taxable 39999 + 12000 - 2000 - 20000 = 29999. | deductible 20,000; deferred 0; taxable income 29,999 | 11 of 11 pass |
| G2 primary production at the line | Other income exactly 40000: the exception does not apply. 8000 deferred. Taxable 40000 + 12000 - 2000 - 12000 = 38000. | deductible 12,000; deferred 8,000; taxable income 38,000 | 11 of 11 pass |
| G3 net capital gain left out | Other income 65000 includes a net capital gain of 30000: 35000 counts. The exception applies. Taxable 65000 + 12000 - 2000 - 20000 = 55000. | deductible 20,000; deferred 0; taxable income 55,000 | 11 of 11 pass |
| G4 exception does not need the income requirement | Other income 30000, investment losses 260000. The income requirement figure is 288000, but s 35-10(4) stands on its own. Taxable 30000 + 12000 - 2000 - 20000 = 20000. | deductible 20,000; deferred 0; taxable income 20,000 | 11 of 11 pass |
| G5 discretion exercised | No test satisfied, but the Commissioner has exercised the discretion (s 35-10(1)(b)). Income requirement not needed. Other income 300000. Taxable 300000 + 12000 - 2000 - 20000 = 290000. | deductible 20,000; deferred 0; taxable income 290,000 | 11 of 11 pass |
| H1 exempt income reduces this years excess | Loss 10000, net exempt income 2000: 8000 deferred (the figures of TR 2001/14 paragraph 171). Income 15000, deductions 25000. | deductible 15,000; deferred 8,000; used up by exempt income 2,000; taxable income 78,000 | 11 of 11 pass |
| H2 exempt income with a test passed | The next year: 8000 brought in, income 22000, deductions 21000, net exempt income 3000. The assessable income test is satisfied, so all 29000 is deductible and exempt income takes nothing (TR 2001/14 paragraph 172). Taxable 80000 + 22000 - 2000 - 29000 = 71000. Open question 2: the other reading gives 74000. | deductible 29,000; deferred 0; taxable income 71,000 | 11 of 11 pass |
| H3 exempt income in a profit year | Income 19000, deductions 5000, 12000 brought in, net exempt income 3000. The brought in loss is cut to 9000 first (s 35-15(2)). 5000 + 9000 = 14000, all absorbed. Nothing deferred; 3000 is used up. Taxable 80000 + 19000 - 2000 - 14000 = 83000. Open question 5: another reading gives 80000. | deductible 14,000; deferred 0; used up by exempt income 3,000; taxable income 83,000 | 11 of 11 pass |
| H4 exempt income spans both losses | 2000 brought in and net exempt income 5000: the 2000 goes to nil and 3000 is left. Income 10000, deductions 15000: excess 5000 less 3000 = 2000 deferred. Used 5000. | deductible 10,000; deferred 2,000; used up by exempt income 5,000; taxable income 78,000 | 11 of 11 pass |
| H5 exempt income exceeds the losses | 1000 brought in, net exempt income 9000, income 10000, deductions 12000. The 1000 and the 2000 excess both go to nil. Used up 3000, not 9000. | deductible 10,000; deferred 0; used up by exempt income 3,000; taxable income 78,000 | 11 of 11 pass |
| H6 loss brought in and break even year | 30000 brought in, net exempt income 3000, income 5000, deductions 5000: 27000 carried on (the figures of example 1.9, year 2, in the explanatory memorandum). | deductible 5,000; deferred 27,000; used up by exempt income 3,000; taxable income 78,000 | 11 of 11 pass |
| H7 exempt income and no losses | Income 30000, deductions 10000, net exempt income 6000, nothing deferred: nothing for s 35-15 to reduce. | deductible 10,000; deferred 0; taxable income 98,000 | 11 of 11 pass |
| J1 part year estimate | Started 1 January. Income 12000; a reasonable full year estimate is 24000 (s 35-30(b)). Satisfied. | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| J2 part year estimate too low | Estimate 19000: not satisfied. 8000 deferred. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| J3 part year without an estimate | No estimate is stated. The file asks; it does not pro-rate. | asks for: reasonable full year estimate of assessable income | 5 of 5 pass |
| J4 part year but another test passed | Three earlier profit years satisfy s 35-35, so no estimate is needed. | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| K1 deferred loss not stated | Whether a loss is brought in must be stated, even if nil. | asks for: deferred loss | 5 of 5 pass |
| K2 exempt income not stated | Net exempt income must be stated, even if nil. | asks for: net exempt income remaining | 5 of 5 pass |
| K3 fringe benefits not stated | Without it the income requirement cannot be worked out. | asks for: reportable fringe benefits total | 5 of 5 pass |
| K4 earlier profit years not stated | It could change the result, so it is asked for. | asks for: number of earlier profit years | 5 of 5 pass |
| K5 assets not confirmed | "None" and "not stated" must not look the same. | asks for: confirmation that all real property and other assets have been stated | 5 of 5 pass |
| K6 market value not stated | Workshop 300000 at reduced cost base falls short; its market value could satisfy the test, so the file asks. | asks for: market value of real property | 5 of 5 pass |
| K7 discretion not stated | Nothing else releases the activity, so the file asks. | asks for: section 35-55 discretion status | 5 of 5 pass |
| K8 net capital gain not stated | A primary production business: s 35-10(4)(b) leaves out any net capital gain. | asks for: net capital gain in other assessable income | 5 of 5 pass |
| K9 kind of business not stated | It decides whether s 35-10(4) can apply. | asks for: kind of business | 5 of 5 pass |
| K10 use percentage not stated | Section 35-50 needs the share of use in the activity. | asks for: percentage of asset use in the activity | 5 of 5 pass |
| K11 whole year or part not stated | Section 35-30(b) depends on it. | asks for: whole year or part year status | 5 of 5 pass |
| K12 written down value not stated | An asset is stated without its value. | asks for: written down value of a depreciating asset | 5 of 5 pass |
| K13 exclusions not confirmed | The preparer must confirm that none of the exclusions applies. | asks for: confirmation that none of the header exclusions applies | 5 of 5 pass |
| K14 only activity not stated | Whether there is another business activity must be stated. | asks for: statement about other business activities | 5 of 5 pass |
| K15 activity assessable income not stated | A core input, asked for even if nil. | asks for: activity assessable income | 5 of 5 pass |
| K16 current year deductions not stated | A core input, asked for even if nil. | asks for: current year deductions | 5 of 5 pass |
| K17 other assessable income not stated | A core input, asked for even if nil. | asks for: other assessable income | 5 of 5 pass |
| K18 other deductions not stated | A core input, asked for even if nil. | asks for: other deductions | 5 of 5 pass |
| K19 earlier year tax losses not stated | A core input, asked for even if nil. | asks for: earlier year tax losses | 5 of 5 pass |
| K20 FHSS released amount not stated | A core input, asked for even if nil. | asks for: FHSS released amount | 5 of 5 pass |
| K21 reportable superannuation contributions not stated | A core input, asked for even if nil. | asks for: reportable superannuation contributions | 5 of 5 pass |
| K22 total net investment losses not stated | A core input, asked for even if nil. | asks for: total net investment losses | 5 of 5 pass |
| K23 taxpayer not stated | No individual is stated to carry on the activity. | asks for: individual carrying on the activity and income year | 5 of 5 pass |
| K24 reduced cost base of real property not stated | An asset is stated without its value. | asks for: reduced cost base of real property | 5 of 5 pass |
| K25 trading stock value not stated | An asset is stated without its value. | asks for: trading stock value | 5 of 5 pass |
| K26 future lease payments less interest not stated | An asset is stated without its value. | asks for: future lease payments less interest | 5 of 5 pass |
| K27 reduced cost base of a right not stated | An asset is stated without its value. | asks for: reduced cost base of a right | 5 of 5 pass |
| K28 net capital gain not stated for arts | As K8, for a professional arts business. | asks for: net capital gain in other assessable income | 5 of 5 pass |
| K29 kind of asset not stated | The kiln has a value and a use percentage but no kind: it would be left out. | asks for: kind of asset | 5 of 5 pass |
| K30 vehicle status not stated | Cars and similar vehicles are not counted, so the file asks. | asks for: car or similar vehicle status of an asset | 5 of 5 pass |
| K31 vehicle status of stock not stated | As K30, for trading stock. | asks for: car or similar vehicle status of an asset | 5 of 5 pass |
| K32 vehicle status of a lease not stated | As K30, for a leased asset. | asks for: car or similar vehicle status of an asset | 5 of 5 pass |
| K33 private dwelling status not stated | Private dwellings and tenant fixtures are not counted, so the file asks. | asks for: private dwelling or tenant fixture status of real property | 5 of 5 pass |
| K34 only deductions stated | With neither the taxpayer nor the income stated, the file still asks. | asks for: individual carrying on the activity and income year | 5 of 5 pass |
| K35 asset with only a reduced cost base | A value with no kind and no use percentage: it would be ignored. | asks for: kind of asset | 5 of 5 pass |
| K36 asset with only a market value | A value with no kind and no use percentage: it would be ignored. | asks for: kind of asset | 5 of 5 pass |
| K37 asset with only a written down value | A value with no kind and no use percentage: it would be ignored. | asks for: kind of asset | 5 of 5 pass |
| K38 asset with only a trading stock value | A value with no kind and no use percentage: it would be ignored. | asks for: kind of asset | 5 of 5 pass |
| K39 asset with only a lease payments value | A value with no kind and no use percentage: it would be ignored. | asks for: kind of asset | 5 of 5 pass |
| R1 partnership | Carried on as a partner: s 35-25 is not encoded. | refuses: section 35-25 partnerships not encoded | 5 of 5 pass |
| R2 company | Division 35 applies only to individuals (s 35-10(1)). | refuses: taxpayer not an individual so outside Division 35 | 5 of 5 pass |
| R3 another activity | A second, different business activity. | refuses: more than one business activity not encoded | 5 of 5 pass |
| R4 bankrupt | Section 35-20 is not encoded. | refuses: section 35-20 bankruptcy not encoded | 5 of 5 pass |
| R5 business related costs | Section 40-880 costs: ss 35-10(2A) to (2D) are not encoded. | refuses: subsections 35-10(2A) to (2D) business related costs not encoded | 5 of 5 pass |
| R6 income year too early | The year ended 30 June 2018. | refuses: income year before 2019 not encoded | 5 of 5 pass |
| R7 income year too late | The year ending 30 June 2028. | refuses: income year after 2027 not encoded | 5 of 5 pass |
| R8 two income years | One income year per fact set. | refuses: more than one income year stated | 5 of 5 pass |
| R9 income requirement depends on order | Income 30000, deductions 5000, 12000 brought in, net exempt income 12000, other income 237000 - 2000 = 235000. With the 12000 as brought in: 235000 + 13000 = 248000, met. With it cut to nil by s 35-15: 235000 + 25000 = 260000, not met. | refuses: income requirement depends on the order of section 35-15 | 5 of 5 pass |
| R10 negative amount | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| R11 two amounts for one input | Two different figures for deductions. | refuses: two different amounts stated for the same input | 5 of 5 pass |
| R12 capital gain more than other income | A net capital gain is part of other assessable income. | refuses: net capital gain exceeds other assessable income | 5 of 5 pass |
| R13 FHSS more than other income | An FHSS released amount is part of other assessable income. | refuses: assessable FHSS released amount exceeds other assessable income | 5 of 5 pass |
| R14 tax losses more than income | Earlier year losses of 90000 against 78000 of income. | refuses: earlier year tax losses exceed the income available | 5 of 5 pass |
| R15 five earlier profit years | Only four earlier years are looked at. | refuses: more than four earlier profit years stated | 5 of 5 pass |
| R16 whole year and part year | The two statements contradict each other. | refuses: activity stated as carried on throughout the year and also as started or stopped | 5 of 5 pass |
| R17 estimate for a whole year | Section 35-30(b) gives an estimate only for a part year. | refuses: full year estimate stated for an activity carried on throughout the year | 5 of 5 pass |
| R18 estimate below actual income | A full year estimate cannot be less than the part year's income. | refuses: full year estimate below the actual assessable income | 5 of 5 pass |
| R19 contradictory kind | Stated as neither and as primary production. | refuses: contradictory kind of business stated | 5 of 5 pass |
| R20 contradictory kind arts | Stated as neither and as professional arts. | refuses: contradictory kind of business stated | 5 of 5 pass |
| R21 discretion both ways | Stated as exercised and as not exercised. | refuses: section 35-55 discretion stated as exercised and also as not exercised | 5 of 5 pass |
| R22 asset counted twice | One asset stated as depreciating and as stock. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| R23 use above 100 per cent | A percentage above 100. | refuses: asset use percentage above 100 | 5 of 5 pass |
| R24 negative asset value | A negative value. | refuses: negative asset value stated | 5 of 5 pass |
| R25 two values for one asset | Two written down values. | refuses: two different values stated for the same asset | 5 of 5 pass |
| R26 vehicle both ways | A car stated also as not a car. | refuses: contradictory description of an asset stated | 5 of 5 pass |
| R27 dwelling both ways | A private dwelling stated also as not one. | refuses: contradictory description of an asset stated | 5 of 5 pass |
| R28 fixture both ways | A tenant's fixture stated also as not one. | refuses: contradictory description of an asset stated | 5 of 5 pass |
| R29 safe harbour | The safe harbour is not the s 35-55 discretion. | refuses: PCG 2022/1 safe harbour not encoded | 5 of 5 pass |
| L1 first income year covered | The year ended 30 June 2019 is the first one covered. As A1. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| L2 part year estimate at the line | An estimate of exactly 20000 is "at least $20,000" (s 35-30(b)). | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| L3 estimate equal to actual income | An estimate equal to the 12000 derived is accepted. Not satisfied. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| L4 break even with three earlier profits | Income 12000, deductions 12000, 3000 brought in. This year is not a profit year, but 3 earlier ones are enough. All 15000 deductible. Taxable 80000 + 12000 - 2000 - 15000 = 75000. | deductible 15,000; deferred 0; taxable income 75,000 | 11 of 11 pass |
| L5 four earlier profit years | All 4 earlier years were profits: 4 of 5. | deductible 20,000; deferred 0; taxable income 70,000 | 11 of 11 pass |
| L6 capital gain left out for primary production | Other income 65000 includes a net capital gain of 30000: 35000 counts (s 35-10(4)(b)). Taxable 65000 + 12000 - 2000 - 20000 = 55000. | deductible 20,000; deferred 0; taxable income 55,000 | 11 of 11 pass |
| L7 professional arts at the line | Other income exactly 40000: the exception does not apply. Taxable 40000 + 12000 - 2000 - 12000 = 38000. | deductible 12,000; deferred 8,000; taxable income 38,000 | 11 of 11 pass |
| L8 other income all capital gain | Other income 30000 is all net capital gain: nil counts. The exception applies. Taxable 30000 + 12000 - 2000 - 20000 = 20000. | deductible 20,000; deferred 0; taxable income 20,000 | 11 of 11 pass |
| L9 other income all FHSS | Other income 12000 is all FHSS released amount: the figure is nil. No test satisfied. Taxable 12000 + 12000 - 2000 - 12000 = 10000. | deductible 12,000; deferred 8,000; taxable income 10,000 | 11 of 11 pass |
| L10 earlier tax losses use all the income | Other income 80000 + profit 20000 - 2000 = 98000, and Division 36 losses of 98000: allowed. The figure is nil. Taxable income before those losses 98000. | deductible 10,000; deferred 0; taxable income 98,000 | 11 of 11 pass |
| L11 order does not matter just below the line | As R9 with other income 226999. With the 12000 as brought in: 224999 + 13000 = 237999. With it cut to nil: 224999 + 25000 = 249999. Met both ways, so the file answers. Taxable 224999 + 30000 - 17000 = 237999. | deductible 17,000; deferred 0; taxable income 237,999 | 11 of 11 pass |
| L12 reduced loss and deductions equal income | 1000 brought in and net exempt income 1000: cut to nil. Deductions 12000 equal income 12000. Nothing deferred; 1000 used up. | deductible 12,000; deferred 0; used up by exempt income 1,000; taxable income 78,000 | 11 of 11 pass |
| L13 car needs no value | A car is not counted, so the file does not ask for its value or use. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| L14 private dwelling needs no value | A private dwelling is not counted, so the file does not ask for its value or use. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| L15 tenant fixture needs no value | A tenant's fixture is not counted, so the file does not ask for its value or use. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| L16 nil values accepted | Nil is a value. Every kind of asset at nil, and a kiln not used this year. | deductible 12,000; deferred 8,000; taxable income 78,000 | 11 of 11 pass |
| L17 order matters exactly at the line | As R9 with other income 227000. 225000 + 25000 = 250000 is not less than 250000, but 225000 + 13000 = 238000 is. | refuses: income requirement depends on the order of section 35-15 | 5 of 5 pass |
| L18 tax losses one dollar too many | 98001 of Division 36 losses against 98000 of income (as L10). | refuses: earlier year tax losses exceed the income available | 5 of 5 pass |
| L19 use of 101 per cent | Just above 100. | refuses: asset use percentage above 100 | 5 of 5 pass |
| M1 negative activity income | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M2 negative deferred loss | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M3 negative earlier profit years | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M4 negative other deductions | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M5 negative earlier tax losses | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M6 negative fringe benefits | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M7 negative super contributions | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M8 negative investment losses | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M9 negative net exempt income | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M10 negative FHSS amount | A negative amount is refused. | refuses: negative amount stated | 5 of 5 pass |
| M12 two estimates | Two different estimates. | refuses: two different amounts stated for the same input | 5 of 5 pass |
| M13 two capital gains | Two different net capital gains. | refuses: two different amounts stated for the same input | 5 of 5 pass |
| P1 asset stated as real property plus depreciating | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P2 asset stated as real property plus stock | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P3 asset stated as real property plus leased | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P4 asset stated as real property plus a right | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P5 asset stated as depreciating plus stock | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P6 asset stated as depreciating plus leased | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P7 asset stated as depreciating plus a right | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P8 asset stated as stock plus leased | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P9 asset stated as stock plus a right | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| P10 asset stated as leased plus a right | One asset cannot be two kinds of asset. | refuses: asset stated as two different kinds of asset | 5 of 5 pass |
| N1 negative reduced cost base | A negative asset value is refused. | refuses: negative asset value stated | 5 of 5 pass |
| N2 negative market value | A negative asset value is refused. | refuses: negative asset value stated | 5 of 5 pass |
| N3 negative trading stock value | A negative asset value is refused. | refuses: negative asset value stated | 5 of 5 pass |
| N4 negative lease payments | A negative asset value is refused. | refuses: negative asset value stated | 5 of 5 pass |
| N5 negative use percentage | A negative asset value is refused. | refuses: negative asset value stated | 5 of 5 pass |
| N6 two values for reduced cost base | Two different values for one asset. | refuses: two different values stated for the same asset | 5 of 5 pass |
| N7 two values for market value | Two different values for one asset. | refuses: two different values stated for the same asset | 5 of 5 pass |
| N8 two values for trading stock value | Two different values for one asset. | refuses: two different values stated for the same asset | 5 of 5 pass |
| N9 two values for lease payments | Two different values for one asset. | refuses: two different values stated for the same asset | 5 of 5 pass |
| N10 two values for use percentage | Two different values for one asset. | refuses: two different values stated for the same asset | 5 of 5 pass |
