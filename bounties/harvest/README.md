# Bounty harvest — a machine-readable mirror of the bounty programme

One directory, plain JSON and JSONL, no dependencies. It is the programme's published
output (bounties, verdicts, accepted-review findings, rule files, worked scenarios)
written in a shape a program can read without parsing HTML or Markdown.

It is a **mirror, not the register**. The register is
[bounties/registry/index.yml](../registry/index.yml) and the bounty pages. Where this
directory and the register disagree, the register governs.

Generated 2026-12-28 by LodgeiT Labs. Rebuilt when a verdict or a rule file lands.

## Files

| File | Records | What it is |
|---|---:|---|
| `bounties.json` | 19 bounties | Catalogue: id, type, status, fee, statutory anchors, path, families |
| `verdicts.jsonl` | 16 verdicts | One line per verdict: who, consent, verdict, date, hashes |
| `findings.jsonl` | 37 findings | Defects reported on `cgt_a1.le` v1.2 (Bounty #14a–14d), one line each |
| `breakit.jsonl` | 18 cases | Break-it fact patterns returned with those verdicts |
| `rules.jsonl` | 7 rule files | Rule-file versions with SHA-256, reasoner pin, counts |
| `scenarios.jsonl` | 62 scenarios | `cgt_a1.le` v1.2 scenarios: hand working and expected answers |
| `probe-scenarios-2026-12-22.le.txt` | 18 scenarios | The adjudication probes (append to `cgt_a1.le` v1.2; each `expects answers` is the reviewer's claimed file answer) |
| `MANIFEST.sha256` | — | SHA-256 of every file above |

Verify from this directory: `sha256sum -c MANIFEST.sha256`.

## Scope of this snapshot

- Verdicts: the 12 registry entries, plus the **four family verdicts returned on Bounty
  #14 (14a, 14b, 14c, 14d)** — all FIX, by D.M. (CPA) — minted into the registry index
  on 22 December 2026 (PR #104). Their rows carry `status: "accepted"` and the
  PII-swept verdict document path.
- Findings and break-it cases: the four #14 verdicts only. The earlier calculator
  reviews (#01–#10) are verdict documents in the registry; their findings are not
  transcribed here.
- Rule files: `cgt_a1.le` v1.2 (the file reviewed, hash unchanged), `cgt_a1.le` v1.3
  (the revised file published 22 December 2026 — 102 scenarios, 239 tests; the 14f
  sign-off is open on its hash), the Division 36 revisions published on Bounties
  #11 and #12, `div35.le` v1.0 (Bounty #18) and `bre.le` v1.0 (Bounty #19), both
  reserved for a first review; their scenarios are in the bounty folders, not
  mirrored here.

## Field reference

### `bounties.json`

Top level: `schema` (`lodgeit.bounty-harvest/v0.1`), `generated_at`, `bounty_count`,
`bounties[]`.

| Field | Meaning |
|---|---|
| `id` | Directory name; the stable bounty id |
| `number` | Bounty number (1–19) |
| `title` | Public title |
| `type` | `calculator_review` · `rule_review` · `legal_opinion` · `research_benchmark` |
| `status` | `paid_reviewed` · `in_review` · `open` · `closed` · `not_open_yet` |
| `fee_ex_gst` | Review fee in AUD, ex GST (`null` where the bounty is priced per family or per case) |
| `statutory_anchors` | Statutory provisions the bounty asks about, as printed on its page |
| `url` | Page on lodgeit.org |
| `path` | Directory in this repository |
| `rule_file` | Path to the rule file under review (rule-review bounties) |
| `families[]` | Bounty #14 only: the six family bounties (id, family code, fee, cap, status) |

### `verdicts.jsonl`

| Field | Meaning |
|---|---|
| `verdict_id` | Stable id, e.g. `v-01-bhunesh-patel`, `v-14a-dm-2026-12-08` |
| `bounty` | Bounty id |
| `family` | `14a`…`14d` for a family review; `null` otherwise |
| `reviewer` | Display form, as the reviewer chose (named, initials, or `verified practitioner`) |
| `credential` | Credential class as recorded in the registry |
| `consent` | `named` · `initialled` · `anonymous` |
| `verdict` | `ACCEPT` · `FIX` · `REJECT` · `FIX_THEN_RE_REVIEW` |
| `date` | Date of the verdict |
| `status` | `paid_reviewed` (registry, invoice paid) or `accepted` (verdict accepted; payment pending invoice) |
| `reward_aud` | Amount paid against the verdict, ex GST (`null` until paid) |
| `verdict_document` | Path to the published verdict document in the registry, or `null` |
| `verdict_sha256` | SHA-256 of the published verdict document (PII-swept) when one exists, else of the returned form |
| `submitted_form_sha256` | #14 family verdicts: SHA-256 of the returned form as submitted, before the PII sweep |
| `findings_reported` | #14 family verdicts: number of findings in the returned form |
| `reviewed_file`, `reviewed_file_sha256` | #14 family verdicts: the file reviewed and its hash |
| `note` | Free text where the registry row carries one |

### `findings.jsonl`

A finding is a specific defect in the file — the rule or line, the provision, and what
the Act requires.

| Field | Meaning |
|---|---|
| `finding_id` | Stable id, e.g. `b14a-F01` (family 14a, finding F1) |
| `ref` | The reviewer's own label: `F1`, `F2`, … |
| `bounty`, `family`, `family_id` | Bounty #14, the family code, and the family bounty directory |
| `finding_type` | The reviewer's word: `wrong_figure` · `silent_default` · `missing_refusal` · `over_refusal` · `documentation` · `wording` |
| `grade` | 1–4, the programme's ladder: 1 wrong figure in scope · 2 silent default · 3 missing / over-refusal · 4 documentation |
| `provisions` | Provision citations from the finding, as the reviewer wrote them |
| `title` | One-line summary written for this harvest |
| `finding` | The finding **verbatim** from the returned verdict form |
| `status` | `reported` — lodged in a verdict, not yet adjudicated; `reproduced` — the file's answer confirmed by a probe on the published hash; `confirmed_from_text` — confirmed against the file's text (wording, documentation, or a rule that is absent) |
| `adjudication` | Present once adjudicated: `{status, date, basis, …}` plus `case`, `reasoner`, `file_sha256` when a probe was run |
| `reported_by` | `verdict_id` of the verdict it came from |

### `breakit.jsonl`

| Field | Meaning |
|---|---|
| `case_id` | e.g. `b14a-breakit-1` (primary case) or `b14a-x01` (supporting case) |
| `family`, `related_findings[]` | Family; the finding(s) the case proves |
| `facts[]` | Fact pattern in the file's own sentences (primary cases, where given in full) |
| `description` | One-line summary (supporting cases, where the verdict gives only the table row) |
| `expected` | Figure the Act gives, with provisions |
| `file_gives` | Figure the reviewer believes the file gives |
| `status`, `reported_by` | As for findings |

### `rules.jsonl`

| Field | Meaning |
|---|---|
| `rule_file_id` | `cgt_a1`, `div36_r1`, `div36_r2`, `div36_r3_1` |
| `version`, `version_date` | Rule file version |
| `file`, `sha256` | Path in this repository and SHA-256 of the file as served |
| `reasoner`, `reasoner_commit`, `swi_prolog` | The reasoner pin the file was built and tested on |
| `rules`, `scenarios`, `tests` | Counts reported for that version |
| `status` | `under_review` · `closed` |

### `scenarios.jsonl`

One line per scenario of `cgt_a1.le` v1.2 (s1–s62).

| Field | Meaning |
|---|---|
| `scenario`, `name`, `disposals` | Scenario id and title; number of disposals in it |
| `working` | The hand derivation from the Act, with provisions (`[statute]` marks a read statute) |
| `expected_answers[]` | `{key, answer}` pairs as the runner checks them |
| `result` | Runner result at v1.2 (`PASS`) |
| `bounty`, `rule_file_id`, `rule_sha256` | Join keys to the catalogue and the rule file |

## Provenance and limits

- Findings, break-it cases and the four #14 verdict rows were transcribed from the four
  returned verdict forms for Bounty #14 (`VERDICT_FORM_14aDevFinal.md` …
  `14dDevFinal.md`; their SHA-256 is `submitted_form_sha256`). The published copy
  (PII-swept; name and credential number reduced to initials) is under
  `bounties/registry/bounty-14-cgt-a1-le-rules/`, and `verdict_sha256` is its hash. The reviewer's text is quoted
  verbatim in `finding`.
- `grade` and `title` are assigned by LodgeiT for this harvest. The reviewer's own
  classification is `finding_type`.
- Rule files are © LodgeiT Pty Ltd, published under the interim notice at
  <https://lodgeit.org/bounties/using-these-files/>. Legislation quoted in them is
  © Commonwealth of Australia.
- Verdicts, findings, break-it cases and scenarios are the programme record, © LodgeiT
  Pty Ltd, and the interim notice at <https://lodgeit.org/bounties/using-these-files/>
  applies to them as it does to the rule files: read, test and build on them; say that
  you did; do not present a changed record as ours.
- Adjudication (22 December 2026): all 37 findings are adjudicated. **19 `reproduced`**:
  the four primary break-it cases and fifteen probe scenarios re-run on the pinned
  reasoner (LogicalEnglish2 `bc5cb5d1`, SWI-Prolog 9.0.4) against `cgt_a1.le` v1.2 —
  the file's answer matched the reviewer's claim in every case (the 163 embedded tests
  still pass). **18 `confirmed_from_text`**: wording, documentation, and rules absent
  from the file, checked against its text. No finding was returned. Each finding carries
  its `adjudication` block with the basis. The probe scenario blocks are in
  `probe-scenarios-2026-12-22.le.txt`: append them to `cgt_a1.le` v1.2 and run
  `runTestsFor` on the pinned reasoner (`bc5cb5d1`) to see each PASS.
- No contact details or registration numbers are included.
- Additive only: fields may be added; existing field names and meanings will not change
  without a version bump in `schema`.

## Joins for a consumer

- `findings.provisions[]` and `scenarios.expected_answers[]` cite provisions as written
  on the page; they are not normalised to a provision id.
- `findings.reported_by` → `verdicts.verdict_id`.
- `scenarios.rule_sha256` → `rules.sha256`; `rules.file` → the rule file.
- `verdicts.bounty` → `bounties.id`; `findings.family_id` → `bounties.families[].id`.

## Bridge to the AU tax ontology (Tax Genii)

The Tax Genii ontology (`lodgeit-labs/au-tax-ontology`, v0.3, WP0 bootstrap) is a
different artefact: six planes (Law, World, Measures, Compute, Report, Time) with a
closed link vocabulary, in-force intervals per version, and Logical English harnesses.
This harvest is not a competing model of the law. It is the programme's publication-side
record — what was reviewed, by whom, with what result — and most of it belongs in that
ontology's Compute and Evidence side, not its Law plane:

| Harvest record | Ontology plane / node type | Note |
|---|---|---|
| `rules.jsonl` | Compute — Executable Rule File | `sha256` is the version hash; `reasoner_commit` the version pin; `implements` → the provision nodes named in `provisions` |
| `verdicts.jsonl` | Evidence — Evidence Document | attestation read against a version hash |
| `findings.jsonl` | no node type yet | a defect claim about an Executable Rule File; `cites` a provision; `finding_type` and `grade` are facets |
| `scenarios.jsonl` | Compute — Fixture | golden answers with hand working |
| `breakit.jsonl` | Compute — Fixture | the counter-example: the figure the file gives that is wrong |
| `bounties.json` | outside the ontology | programme catalogue |

Three cautions for an importer:

1. **No field here is a temporal interval.** `date`, `version_date` and the dates in
   `working` are administrative. In-force intervals, `applies_to` anchors and change
   points come from the legislation (the ontology's `in_force: {from, to}` and
   `applies to`), not from this directory.
2. **The v0.3 vocabulary has no predicate for attestation.** The closed Law list and
   `cross_plane_predicates.v1.yaml` cover law, measure and compute relations, but not
   "a practitioner has read this version and attested it". That is an Open Item the
   harvest makes visible: candidates are `attested by` (Executable Rule File → Verdict
   document), `reports defect in` (Finding → Executable Rule File), `cites`
   (Finding → Provision).
3. **Provisions are cited as written, not normalised** to provision ids. Map them to
   the Law-plane provision nodes before joining them to anything.
