# Bounty #19 (base rate entities and franking rate): cover note

**To:** the reviewer
**From:** Andrew Noble, LodgeiT
**Date:** 28 December 2026

## What you are being sent

- `02-bre-rules.le.txt`, version 1.0, SHA-256 `990fb93903b6b54bc181f949dc83d3ecd1c12f790c9d7219423fa1078ac01d15`
- `01-how-to-read.md` (read this first, ten minutes)
- `03-verdict-form.md`
- `04-questions-for-reviewers.md`

The file is 144 rules, 191 fictional scenarios and 2,281 embedded tests. Of the 144 rules, **50 state the law or the scope**. The other 94 are marked "Mechanical" or "Implementation note": checks for missing or contradictory facts, and arithmetic helpers. You can skim those.

Every test passes on the reasoner it was built against (`LogicalEnglish2` at `a4c314b`, SWI-Prolog 9.0.4). A test passing means the file agrees with the figures we worked by hand. It does not mean we read the Act correctly. That is what you are being paid for.

**Status: under review.** No practitioner has signed this file.

## Terms

- **$900 ex GST**, about 5 hours. Paid on receipt of your invoice once your completed verdict is accepted.
- **A REJECT is worth the same as an ACCEPT.** A polite approval of something wrong is the one outcome we cannot use.
- **On top of the fee, a bonus for each accepted finding**, by grade: a plausible wrong figure $100; a fact the Act requires that the file silently assumed $75; a case it should refuse but answers, or the reverse, $50; a test, comment or documentation defect $25. A finding is accepted when we reproduce it on the hash above. There is no cap.
- **Verdict by Monday 4 January 2027.** Say if you need longer.
- **Named credit by default** in the public reviewer registry, with the verdict hash and the file hash. You can choose initials or anonymous on the form.
- Return the form, filled in, as the .md file attached to an email to support@lodgeit.net.au.

## A completed review

1. The verdict form filled in, with rules identified by their first line.
2. At least three scenarios traced by hand, named on the form.
3. At least two fact patterns of your own, with the answer you expect. You do not need to run anything: we run them and send you what the file said.
4. Answers to questions 1, 3 and 5 in `04-questions-for-reviewers.md`. The others are optional and valued.

## What you are asked to review, and what you are not

- **Review:** every rule whose comment names a section. Does the "If ... then ..." comment state the law? Does the rule under it do what the comment says?
- **Skim:** rules marked "Mechanical" or "Implementation note". They are engineering, not claims about the Act.
- **Out of scope** (refused, with a reason): life insurers, RSA providers, pooled development funds, non-profit companies, medium credit unions, companies taxed as trustees, corporate limited partnerships, public trading trusts, subsidiary members of consolidated groups, and income years outside 2021-22 to 2026-27. If you think one of these makes the file unusable in practice, say so under Q8 of the form.
- **Not worked out here:** aggregated turnover. The preparer states it.

## AI use

You may use AI to find provisions or test your understanding. The verdict, the findings and the fact patterns must be your own judgement, and the form asks which provisions you read yourself.

## The question we value most

Can you construct facts, inside the stated scope, where the file gives a plausible rate or credit that is wrong?

Andrew
