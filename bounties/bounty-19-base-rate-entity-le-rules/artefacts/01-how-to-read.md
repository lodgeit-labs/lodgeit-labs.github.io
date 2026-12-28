# How to read the base rate entity rules (ten minutes)

You are reading a legal specification, not code. Each rule is an English sentence: a conclusion, then **if**, then conditions. The file runs, but you do not need to run it. Open `02-bre-rules.le.txt` in Notepad or your browser.

## The shape of the file

1. **Header.** What it decides, what it refuses, what it assumes of the facts. Read this first.
2. **`the templates are:`** Every sentence the file understands. Lines ending `; undefined.` are the facts a preparer states. The rest are conclusions.
3. **`the knowledge base bre includes:`** The rules, in five parts:
   - **A** what counts as passive income (s 23AB)
   - **B** assessable income, the two base rate entity tests (s 23AA) and the tax rate (s 23(2))
   - **C** the franking rate and the maximum franking credit (ITAA 1997 ss 995-1(1), 202-60)
   - **D** refusals
   - **E** missing facts
4. **Scenarios** A1 to P5. Each has the hand working, the facts, then `expects answers` lines saying what the file must answer.
5. **Queries.** The twelve questions a scenario can ask.

**If you have limited time, spend it on Parts A and C.** That is where returns go wrong.

## Reading a rule

```
% If the company did not exist in the previous income year then its corporate
% tax rate for imputation purposes is the base rate entity rate, 25%
% (s 995-1(1), definition, paragraph (b)). This year's figures do not matter.
the imputation rate of a company is 25 per cent
    if the franking of the company is assessable
    and the company did not exist in the previous income year.
```

Lines starting `%` are our comment: what we think the provision says. The lines below are the rule. Ask two questions of each:

- **Does the comment state the provision correctly?**
- **Does the rule do what the comment says?**

"A company", "a trust" and "an amount" stand for whatever the facts supply. "A trust" in a rule covers a partnership too. Capital letters such as `P` are working figures. `it is not the case that` means not. `the sum of each value such that` adds up every match.

## The words the file uses

| Phrase | Meaning |
|---|---|
| passive income | Base rate entity passive income, as s 23AB defines it |
| passive net income of a trust | The part of its net income that comes from passive kinds of income |
| imputation rate | Corporate tax rate for imputation purposes: the rate the company franks at |
| lender or licensee covered by paragraph 23AB(2)(a) | A company whose own interest is not passive income: a financial institution, credit licensee, and so on |
| is assessable | Nothing refuses the case and nothing is missing, so the file will answer |

## Three kinds of answer

- **A figure or a rate.**
- **"cannot be assessed because ... is missing."** Franking facts are asked for separately, so a missing franking fact does not hold up the tax rate.
- **"is refused because ..."** Outside the scope, or the facts contradict each other.

It never fills a gap with an assumption. If you find one it does fill, that is a finding.

## One scenario, start to finish

Scenario **E2**. This year the company has rent of 300,000 and trading income of 100,000. Turnover is 46 million. It pays a dividend of 70,000. Last year 82% of its income was passive and turnover was 48 million.

- This year: 300,000 of 400,000 is 75% passive, and turnover is under 50 million. It is a base rate entity. **Tax rate 25%.**
- Franking uses last year's figures: 82% is over 80%. **Franking rate 30%.**
- Maximum franking credit: 70,000 x 30/70 = **30,000**.

Now try **D3**, **K3** and **D18**. They go with the three questions we most want your view on.
