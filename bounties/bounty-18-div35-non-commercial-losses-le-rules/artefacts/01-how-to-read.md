# How to read the Division 35 rules (ten minutes)

You are reading a legal specification, not code. Each rule is an English sentence: a conclusion, then **if**, then conditions. The file runs, but you do not need to run it. Open `02-div35-rules.le.txt` in Notepad or your browser.

## The shape of the file

1. **Header.** What it decides, what it refuses, what it assumes of the facts. Read this first.
2. **`the templates are:`** Every sentence the file understands. Lines ending `; undefined.` are the facts a preparer states. The rest are conclusions.
3. **`the knowledge base div35 includes:`** The rules, in five parts:
   - **A** the four tests (ss 35-30 to 35-50)
   - **B** the income requirement, the $40,000 exception, and what switches the deferral rule off (s 35-10(1), (2E), (4))
   - **C** the deferral rule and exempt income (ss 35-10(2), 35-15)
   - **D** refusals
   - **E** missing facts
4. **Scenarios** A1 to N10. Each has the hand working, the facts, then `expects answers` lines saying what the file must answer.
5. **Queries.** The eleven questions a scenario can ask.

**If you have limited time, spend it on Parts B and C.** That is where the money is.

## Reading a rule

```
% If the income requirement is met and at least one of the four tests is satisfied
% then the deferral rule does not apply (s 35-10(1)(a)).
an activity is released because income requirement met and at least one test satisfied
    if the activity meets the income requirement
    and the activity satisfies the a test.
```

Lines starting `%` are our comment: what we think the provision says. The lines below are the rule. Ask two questions of each:

- **Does the comment state the subsection correctly?**
- **Does the rule do what the comment says?**

"An activity", "a test" and "an amount" stand for whatever the facts supply. Capital letters such as `T` are working figures. `it is not the case that` means not. `the sum of each value such that` adds up every match. `satisfies the a test` reads oddly: it means "satisfies any one of the tests".

## The words the file uses

| Phrase | Meaning |
|---|---|
| released | Something in s 35-10(1) switches the deferral rule off: the income requirement plus a test, the Commissioner's discretion, or the s 35-10(4) exception |
| makes no difference | There is no excess, and no deferred loss for exempt income to reduce, so the tests do not matter |
| loss deferred from earlier years | An amount s 35-10(2)(b) brought into this year |
| net exempt income remaining | Net exempt income left after ss 36-10 and 36-15 |
| used up by net exempt income | Loss that s 35-15 removes for good: not deducted and not deferred |

## Three kinds of answer

- **A figure.**
- **"cannot be assessed because ... is missing."** Facts about the four tests are asked for only if they could change the answer. A profitable activity is not asked about its assets.
- **"is refused because ..."** Outside the scope, or the facts contradict each other.

It never fills a gap with an assumption. If you find one it does fill, that is a finding.

## One scenario, start to finish

Scenario **A1**. Income from the craft stall is 12,000 and deductions are 20,000. No test is satisfied.

- The deductions exceed the income by 8,000 (s 35-10(2)).
- 12,000 is deductible this year. 8,000 is deferred.
- Income requirement figure: 80,000 of other income less 2,000 of other deductions = 78,000. The 8,000 excess is disregarded (s 35-10(2E)).
- Taxable income: 80,000 + 12,000 - 2,000 - 12,000 = 78,000.

Now try **B4**, **H2** and **H3**. They carry the three questions we most want your view on.
