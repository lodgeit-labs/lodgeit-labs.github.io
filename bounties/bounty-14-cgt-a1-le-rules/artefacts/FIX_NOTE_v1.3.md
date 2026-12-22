# cgt_a1.le — revision 1.3: fix-to-finding note

**Date:** 2026-12-22
**Base:** `cgt_a1.le` v1.2, SHA-256 `3cdb679a02e4cda09101cd8014b1b3db34de32be4603a1b4f5ff9b9953f2ad00`
**This revision:** `rules/cgt/v1.3/cgt_a1.le`, SHA-256 `c4b7a724820eca3c79cfe8754151043c5645944a591e5a72119ebac351675e13`
**Reasoner:** LogicalEnglish2 `bc5cb5d1717634d6ca131e9689f49a0762310d3e`, SWI-Prolog 9.0.4
**Tests:** 239 / 239 pass (163 embedded at v1.2 + 76 new expectations in s63–s102; s24 corrected)
**Status:** published 22 December 2026. The 14f sign-off bounty is open on this hash.

## Addressed

| Finding | Disposition | Change | Proved by |
|---|---|---|---|
| 14a-F6 | fixed | refusal: two disposals of the same asset not encoded | s65 |
| 14a-F9 | fixed | refusal: acquisition on 13 May 1997 needs the time of day | s64 |
| 14b-F1 | fixed | refusal: Treasury Laws Amendment (Tax Reform No. 1) Act 2026 from 1 July 2027 not encoded | s63 |
| 14b-F4 | fixed | refusal: asset stated both a collectable and a personal use asset. Whole-item market-value test (s 118-10(2)) for an interest in a collectable | s66, s100, s101, s102 |
| 14b-F5 | fixed | refusal: improvements to a pre-CGT asset not encoded | s67 |
| 14b-F7 | fixed | item 4 exemption no longer excludes a complying superannuation entity | s68 |
| 14b-F9 | fixed | CGT event type is now a required input (the file no longer assumes A1); every scenario states it | s42, all scenarios |
| 14c-F1 | fixed | the 1 July 2027 refusal (s63); s 115-100 citations updated (individuals (aa), trusts (ab)) | s63 |
| 14c-F5 | fixed | refusal: resident-day count exceeds the discount testing period; refusal: contradictory residency facts (throughout the ownership + part of the period) | s70, s71 |
| 14c-F9 | fixed | s 115-120 refusal restricted to trust / complying superannuation entity; comment corrected | s57 |
| 14d-F2 | fixed | net capital loss is also blocked by a refused or incomplete disposal (three-answer rule) | s69 |
| 14d-F4 | fixed | income year 2028 onwards refused by the 1 July 2027 date limit | s63 |
| 14b-F2 | fixed | Norfolk Island test now asks whether the taxpayer was a resident just before 24 October 2015 and whether the asset would have been exempt then (IT(TP)A s 102-25(2)(a), (d)) | s18, s74, s75 |
| 14b-F3 | fixed | gift under the Cultural Gifts Program disregarded (s 118-60(2)). The s 118-60(3) buy-back condition is assumed | s72 |
| 14b-F6 | fixed | refusal: second-hand plant in residential rental premises (s 40-27(2)) is CGT event K7 | s73 |
| 14c-F4 | fixed | resident-day input now reads "an Australian resident, but not a temporary resident, for N of the days" (s 115-115(2)) | s76 |
| 14a-F1 | fixed | deducted amounts and input tax credits stated by element. Div 43 on an improvement made after 30 June 1999 is excluded from the cost base of a pre-13 May 1997 asset (s 110-45(1A)); a pre-1 July 1999 improvement deduction stays in | s77, s80 |
| 14a-F2 | fixed | deducted second and third element costs excluded from the cost base of a pre-13 May 1997 asset (s 110-40(2)) | s78 |
| 14a-F10 | fixed | input tax credits applied element by element: credits on costs of ownership reduce the cost base but not the reduced cost base | s79 |
| 14c-F3 | fixed | residency at the time of the disposal is a required input when residency during part of the discount testing period is stated | s83, s84 |
| 14c-F6 | fixed | the mixed-percentage refusal now fires only where two or more discount gains carry different percentages. s24 now gives $6,536.95 | s24, s81 |
| 14c-F7 | fixed | refusal: an asset acquired under an earlier roll-over (s 115-30) | s82 |
| 14d-F5 | fixed | same change as 14c-F6 | s24, s81 |
| 14a-F3 | fixed | s 112-20(2): a share or unit issued by a company or trust for less than market value gets no market value substitution; first element is the amount paid | s85 |
| 14a-F4 | fixed | s 112-20(3): no market value substitution where the asset was acquired for no consideration through CGT event D1, another entity's non-CGT act, or shares or units issued for nil; first element nil | s86, s87, s88 |
| 14a-F5 | fixed | GST included in the money proceeds excluded from capital proceeds (s 116-20(5)); required input where the asset has input tax credits | s89, s92 |
| 14b-F11 | fixed | refusal: other s 118-37 heads (trustee compensation, vouchers, tax offset rights, NRAS, firearms surrender, WWII payments) | s91 |
| 14c-F8 | fixed | refusal: s 115-45 share or unit discount where the taxpayer (alone or with associates) owns at least 10 per cent and the entity is not widely held | s90 |
| 14a-F8 | fixed | refusals: proceeds that cannot be valued (s 116-30(2)(a)), not received (s 116-45), repaid (s 116-50); recoupment of expenditure (ss 110-40(3), 110-45(3), 110-55(6)); previous owner's deductible capital expenditure (s 110-45(4)) | s94 |
| 14d-F1 | fixed | refusal: a prior-year loss with disposals in more than one income year (it would be applied in full in each later year) | s93 |
| 14c-F2 | fixed | refusal: a company (other than a listed investment company) with an asset acquired at or before 21 September 1999 and an event after that date (automatic indexation, s 110-36(1),(2)) (s95, s96); refusal: an event on or before 21 September 1999, where indexation applies to every taxpayer (s 114-5(1)) (s41 d3, s51 d1) | s95, s96, s41, s51 |
| 14d-F3 | fixed | refusals where a prior-year loss cannot be applied: bankruptcy or release from debts (s 102-5(2)); forgiven commercial debt; Subdivision 165-A; Subdivision 165-CB | s97, s98 |
| 14c-F10 | fixed | refusal: acquisition on 28 February, event on 29 February of the next year (TD 2002/10 paragraph 2 reading) | s99 |
| 14a-F7 | fixed (documentation) | comment: the contract date input is the contract date, or the change of ownership if there is no contract (s 104-10(3)(b), s 109-5) | comment |
| 14b-F8 | fixed (documentation) | comment: the s 118-20 input includes exempt and non-assessable non-exempt income; excludes balancing adjustments and off-market buy-back dividends | comment |
| 14b-F10 | fixed (documentation) | comments: trading stock includes partnership and trust stock and the s 70-30 election; car within s 995-1; depreciating asset includes Div 355 and the "would have been" limb | comment |
| 14d-F6 | fixed (documentation) | comment: the collectable losses output is the amount carried forward after the year; the loss inputs are unapplied at the start of the earliest year | comment |

## Not yet addressed (0 findings)

All 37 findings are addressed. Division 114 index numbers themselves are not
encoded: every indexation case is refused.

## New scenarios

s63 event from 1 July 2027 · s64 acquisition on 13 May 1997 · s65 two disposals
of the same asset · s66 collectable and personal use asset · s67 pre-CGT asset
with improvements · s68 complying super fund policy · s69 refused disposal no
net capital loss · s70 resident days exceed the period · s71 contradictory
residency facts · s72 cultural gifts program · s73 second hand plant
residential rental · s74 Norfolk Island moved in · s75 Norfolk Island moved
out · s76 temporary resident days not counted · s77 pre 1997 improvement
deducted · s78 deducted incidental costs pre 1997 · s79 ownership cost credits
· s80 improvement deducted before 1 July 1999 · s81 two discount percentages
with loss · s82 earlier rollover refused · s83 missing residency at disposal ·
s84 foreign at disposal with part period · s85 undervalue share issue ·
s86 units issued for nil · s87 acquired through d1 · s88 acquired through non
cgt act · s89 gst on sale · s90 closely held share refused · s91 other 118-37
heads refused · s92 missing gst on sale · s93 prior loss across two years · s94 proceeds and
recoupment matters refused · s95 company automatic indexation refused · s96
company acquired after 1999 · s97 bankruptcy loss not applied · s98 company
165-a loss not applied · s99 leap day after 28 february · s100 quarter share whole item over 500 ·
s101 quarter share whole item under 500 · s102 interest missing whole value.

## Publication

- Published 22 December 2026. This revision is the file the 14f sign-off bounty is open on.
- Engineered provenance markers are in the file (the standard requires them on every revision from this one); the register itself is not published.
- The 14a–14d findings were reproduced and fixed against `cgt_a1.le` v1.2 (SHA-256 `3cdb679a02e4cda09101cd8014b1b3db34de32be4603a1b4f5ff9b9953f2ad00`).
