# LodgeiT built a 2026 compliance engine, then hid it behind 2018 copy

*Strategic assessment of LodgeiT’s public positioning and product stack against Xero, The Access Group, MYOB, Wolters Kluwer, and GovReports as of November 2026—followed by a complete, publish-ready recraft of `lodgeit.net.au/advantage/`.*

> **Core Verdict:** LodgeiT already owns five structural wedges that Australia’s incumbent stacks cannot easily copy: ledger-agnostic ingestion without a proprietary GL, a single canonical Master of Record built for multi-entity family groups, unlimited-seat pricing, a full AUSTRAC Tranche 2 AML/CTF loop, and 23 live deterministic calculators plus the SBRM engine over MCP. Yet the live [/advantage/](https://lodgeit.net.au/advantage/) page is ~180 words of generic legacy copy that mentions none of them.

**Headline Benchmark — A$81,516/yr:** Verified annual stack spend (ex GST) for a 10-seat, 300-entity Silver+ Australian Xero tax practice—compared with **A$6,636/yr ex GST** (A$7,300 inc GST) for unlimited-seat [LodgeiT Growth](https://lodgeit.net.au/pricing/).

## Where LodgeiT’s public story lags behind its engineering

Auditing [/for-accountants/](https://lodgeit.net.au/for-accountants/), [/advantage/](https://lodgeit.net.au/advantage/), and eight product pages against LodgeiT’s live November 2026 architecture reveals an unusual inversion: most software vendors over-market thin products, while LodgeiT under-markets a deep, coherent stack.

On [/for-accountants/](https://lodgeit.net.au/for-accountants/), leading with *QuickBooks ProAdvisor* and QuickBooks Online auto-invoicing accidentally signals to Xero-dominant Australian firms that LodgeiT is a QBO ecosystem tool—obscuring the exact ledger-agnostic pitch that lets a firm keep trading SMEs on Xero while switching off Xero Practice Manager (XPM), Workpapers Plus (A$45/seat/mo), and A$7/mo dormant Xero Ledgers.

Meanwhile, [/advantage/](https://lodgeit.net.au/advantage/) repeats its hero paragraph verbatim at the bottom, cites an unsubstantiated claim about “developing internal controls procedures,” and omits ClientRelay, AUSTRAC Tranche 2 AML/CTF, the [LodgeiT Clients API](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Fupdates%2Fthe-lodgeit-clients-api-is-now-in-public-preview%2F), [AI that calculates](https://lodgeit.net.au/ai-that-calculates/), and the [SBRM accounting engine](https://lodgeit.net.au/sbrm/) entirely.

| Page / Surface | Verified Gap or Friction (Nov 2026) | Required Fix |
| :--- | :--- | :--- |
| [/advantage/](https://lodgeit.net.au/advantage/) | ~180 words of generic 2018-era prose; repeats hero copy at footer; zero mention of ClientRelay, AML/CTF, MCP calculators, SBRM, Master of Record, or seat-tax economics. | Replace completely with the 6-pillar architectural blueprint below. |
| [/for-accountants/](https://lodgeit.net.au/for-accountants/) | Heavy QBO ProAdvisor framing masks Xero/MYOB/Excel ledger-agnosticism; zero mention of AI/MCP/SBRM outside nav; omits TCO contrast against per-seat stacks. | Elevate Xero + QBO + MYOB parity above the fold; add direct link to recrafted `/advantage/` and TCO comparison. |
| [/kyc-aml-checks/](https://lodgeit.net.au/kyc-aml-checks/) | Still states *"AML program tools – in development"*, lagging behind the full Firm Compliance module already built in dev (Firm Risk Assessment rollup, AMLCO roles, Training, PDD, SMR, Annual Report). | Sync public copy with production release timing; lead with the closed Client-to-Firm AUSTRAC Tranche 2 loop once live. |
| [/legal-document-template/](https://lodgeit.net.au/legal-document-template/) & [/functionality/](https://lodgeit.net.au/functionality/) | Visible internal placeholder `(for future promo)` on Legal Docs; typos on Functionality (`Audit tralis`, `syn'c`, `Here/NOA`); stale “coming soon” note on Working Papers. | Immediate 30-minute copy scrub across capability pages so enterprise evaluators do not question QA discipline. |
| [/engage-and-get-paid/](https://lodgeit.net.au/engage-and-get-paid/) | Automated invoicing currently syncs to QBO only (*“API access for other invoicing software is on the way”*)—a real adoption friction for Xero-first practices. | State QBO billing rail transparently today and publish Xero/Stripe invoicing roadmap milestone. |

## Why LodgeiT’s architecture wins against fragmented stacks

Across Australian tax software, every major incumbent suffers from one of two structural traps: either a **single-ledger walled garden** that forces firms into fragile four-to-six-app sync meshes (Xero), or a **private-equity roll-up of legacy desktop and cloud databases** stitched together with an AI marketing veneer (The Access Group, MYOB). LodgeiT sidesteps both by keeping one canonical compliance Master of Record and pulling cleanly from whatever ledger the client already uses.

### Hub-and-spoke Master of Record vs. multi-vendor XPM sync collisions

- **Fragmented XPM Stack:** Peer-to-peer sync collisions across XPM (2012 WorkflowMax DB), Karbon, FYI Docs, Ignition, NowInfinity, and BGL—where zero XPM/Tax/Journal webhooks force polling and cause field blanking, duplicate contacts, and overnight WIP washup hacks.
- **LodgeiT Directional Architecture:** Xero, QBO, MYOB, and Excel/BGL ledgers feed one canonical `.NET` Master of Record (with ClientRelay `provisional:*` quarantine upstream), outputting Working Papers/SPFR/Tax Returns, AUSTRAC AML/CTF controls, and deterministic MCP/SBRM verification.

### Annual TCO Comparison (10-Seat, 300-Entity Australian Tax Practice)

Unlimited-seat LodgeiT Growth leaves **A$27,888 to A$74,880/yr headroom** against Xero-anchored stacks.

| Stack Configuration | Scope & Components | Annual Spend (AUD ex GST) |
| :--- | :--- | ---: |
| Full Xero 10-Seat Stack | Incl. Dext, BGL, ChangeGPS, Spotlight, Workpapers+, Karbon, FYI, Ignition, FuseSign, 100 Xero Ledgers | A$81,516 |
| 4-App Xero + Holding Tax | Karbon, FYI, Ignition, Workpapers+, FuseSign, 100 dormant Xero Ledgers | A$34,524 |
| Raw 4-App Seat Combo | Karbon, FYI, Ignition, Workpapers+ (excl. e-sign & dormant Xero Ledgers) | A$24,948 |
| **LodgeiT Growth (Base)** | **Unlimited seats & clients, 2,500 forms** (+ optional ClientRelay $0–$1,199/yr) | **A$6,636** |

*Benchmark basis: 10-seat Silver+ Australian tax firm managing 300 entities (150 SMEs, 100 dormant holding trusts/companies, 50 SMSFs). LodgeiT Growth is A$7,300/yr inc GST (A$6,636 ex GST) effective 1 October 2026 ([LodgeiT Oct 2026 Pricing](https://help.lodgeit.net.au/support/solutions/articles/60001647539-changes-to-lodgeit-pricing-from-1-october-2026)), excluding optional ClientRelay Engage tiers ($0–$99.95/mo), Helm, and per-check KYC (~$5.50/person). Xero figures from November 2026 attached Xero Ecosystem Audit and Battlecard.*

## Six-way competitive reality check (November 2026)

To sharpen LodgeiT’s positioning without overclaiming, every competitor below is assessed on verified November 2026 architecture and documented Australian accountant pain points—including one important correction regarding Wolters Kluwer’s Australian footprint.

| Dimension | LodgeiT | Xero Ecosystem | The Access Group (AU) | MYOB (AU Practices) | Wolters Kluwer (AU) | GovReports |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Core Architecture** | Single Master of Record (.NET + Clients API + ClientRelay); ledger-agnostic; MCP + file-over-app | 2012 WorkflowMax DB inside 2026 Partner Hub; 4–6 vendor sync mesh; 0 XPM/Tax/Journal webhooks | PE roll-up of 7+ disparate apps (HandiSoft, APS, Elite, Salesforce APM, ChangeGPS, Fathom, ATO SmartDocs) behind Access Evo | Dual-track: on-prem SQL (AE/AO) bridged to cloud Practice Compliance + unbundled Practice Mgmt & Nimbus | 100% Azure cloud CCH iFirm (13+ modular apps); CCH Integrator for MNEs | Cloud SBR/PLS lodgment portal + lightweight Office Mgr & IAM Ledger |
| **Pricing & Seat Tax** | A$120–A$7,300/yr inc GST; unlimited users & clients; ClientRelay $0–$99.95/mo | A$34,524–A$81,516/yr (10-seat stack); Workpapers+ A$45/seat/mo; API A$1,445/mo + A$2.40/GB | Opaque multi-year contracts; 3-mo cancellation notice; paid FlightPaths & Zap Data Hub add-on | A$0 Starter Compliance (Partner Program credits frozen Nov 2025); Core/Pro tiered; AE/AO opaque | Per-user, per-module licensing (opaque AUD; global benchmarks ~US$640–$1,295/user/yr) | A$348/yr + PAYG or A$636–$3,528/yr + A$13.17/mo extra users |
| **Ledger Lock-In** | None (Xero, QBO, MYOB APIs + Excel/LSU + BGL) | Xero-anchored; A$7/mo Xero Ledgers for dormant trusts/companies | Access Ledger + paid Zap Data Hub for external TB pulls | Partner incentives tied to MYOB Business / AccountRight ledgers | Ledger-agnostic via CCH iFirm Client Accounting | Basic IAM Ledger + CSV/MYOB/QBO imports |
| **Workpapers & SPFR** | Single-import populates Working Papers, SPFR & Tax Return; bitemporal ATO validators | Div 7A/CGT/HP gated behind A$45/seat/mo Workpapers Plus; off-ledger drift | Excel Workpapers by ChangeGPS bundled in Access Ledger | Cloud Client Accounting + 30+ workpapers; gaps vs. AE Statutory Reporter | CCH iFirm Workpapers + Client Accounting (2-way sync July 2025) | None (no SPFR or electronic workpapers) |
| **AUSTRAC AML/CTF** | Live pay-per-check (~$5.50/person) + bulk KYC/UBO; full Firm Compliance built in dev | None native; requires third-party portals & per-check add-ons | EngageAML powered by FrankieOne (May 2026) | Not native in Practice Compliance | CCH iFirm AML (ID, biometric, PEP/sanctions, monitoring) | None |
| **AI & Determinism** | 23 live deterministic MCP calculators + 6-check SBRM + Tax Genii (Div 36 rules engine; LLM+citations elsewhere) | JAX beta (SME invoicing/bank rec only); zero tax/Div 7A logic; API AI training ban | Access Evo Copilot / Agentic (Microsoft OpenAI wrapper + AASB skill) | AI account mapping in Client Accounting; AI BAS beta | CCH iFirm Virtual Agent & iKnowConnect AI | None |

### The Access Group: PE roll-up under an AI wrapper

Access Group assembled its Australian accounting footprint via acquisitions—**HandiSoft** (June 2021), **Reckon APS & Elite** (May 2022, A$100M), **Fathom** (Aug 2022), **ChangeGPS** (Feb 2024), **ATO SmartDocs** (Aug 2025), and **FrankieOne/EngageAML** (May 2026) ([Access Group](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Fabout%2Fnews%2Fthe-access-group-acquires-reckon-accountants-group%2F), [FrankieOne](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Fabout%2Fnews%2Fthe-access-group-teams-up-with-frankieone-to-deliver-bank-grade-aml-ctf-infrastructure-to-australian-accountants%2F)). As of November 2026, Access still maintains [seven separate product lines](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Faccounting-practices%2F) across SQL desktop installers (HandiSoft 2026, APS 2026.4.0) and a [Salesforce-backed cloud PM](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Fproducts%2Faccess-accountants%2Fpractice-management%2F), with **Access Evo** sitting on top as an SSO/Copilot overlay. Even in Access’s cloud suite, automated trial-balance collection requires a paid **Zap Data Hub** add-on ([Access Accountants](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Fproducts%2Faccess-accountants%2F)). November 2026 practitioner reports cite severe APS-to-Access Cloud migration regressions, manual HandiLedger-to-HandiTax gaps, and strict 3-month cancellation lock-in ([r/AustralianAccounting](https://www.google.com/search?q=https%3A%2F%2Fwww.reddit.com%2Fr%2FAustralianAccounting%2Fcomments%2F1xnfku4%2Fanyone_here_uses_access_handisoft_access_group%2F)).

### MYOB: Dual-track SQL debt and partner freeze

MYOB still ships annual on-premise SQL Server updates for **AE/AO** (e.g., [2026.0](https://www.google.com/search?q=https%3A%2F%2Fpractice-support.myob.com%2Fpsinstall%2Fmyob-ae-ao-release-notes-2026-0-5-4-58-australia)) while trying to bridge firms to cloud [MYOB Practice Compliance](https://www.google.com/search?q=https%3A%2F%2Fwww.myob.com%2Fau%2Faccountants-and-bookkeepers%2Fproducts%2Fpractice-compliance). Desktop BAS was killed in September 2024 ([MYOB Community](https://www.google.com/search?q=https%3A%2F%2Fcommunity.myob.com%2Fdiscussions%2Faetax%2Famend-a-bas%2F889183)), AE/AO has suffered SBE depreciation pool integration errors ([MYOB Community](https://www.google.com/search?q=https%3A%2F%2Fcommunity.myob.com%2Fdiscussions%2Faetax%2Fdepreciation-not-integrating-correctly-into-myob-ae%2F902647)) and a 2026 Lodgment Manager date-picker cap ([MYOB Known Issues](https://www.google.com/search?q=https%3A%2F%2Fpractice-support.myob.com%2Fsupps%2Ftax-2025-known-issues)), and 2026 Practice Compliance logged FBT declaration printing bugs ([MYOB Practice Tax](https://www.google.com/search?q=https%3A%2F%2Fwww.myob.com%2Fau%2Fsupport%2Fmyob-practice%2Ftax%2Fknown-issues-in-myob-practice-tax)). Document management (Nimbus) and Practice Management remain unbundled, and MYOB froze Partner Program Status Credits from 1 November 2025 ([MYOB Partner Terms](https://www.google.com/search?q=https%3A%2F%2Fwww.myob.com%2Fau%2Flegal%2Fpartner-program-terms)).

### Wolters Kluwer: Cloud in AU, bloated by modular seat tax

**Important nuance for your messaging:** while Wolters Kluwer still maintains desktop legacy tax suites in North America ([CCH ProSystem fx](https://www.google.com/search?q=https%3A%2F%2Fwww.wolterskluwer.com%2Fen%2Fsolutions%2Fcch-prosystem-fx%2Ftax)), in Australia [CCH iFirm](https://www.google.com/search?q=https%3A%2F%2Fwww.wolterskluwer.com%2Fen-au%2Fsolutions%2Ftax-and-legal%2Fpractice-management-software) is 100% Azure cloud (paired with enterprise CCH Integrator). Attacking WK in Australia for “old desktop legacy” will miss the mark with informed buyers. Its real Australian vulnerability is **13+ unbundled per-user, per-module licences** (global benchmarks ~US$640–$1,295/user/yr; [Sole App](https://www.google.com/search?q=https%3A%2F%2Fsoleapp.com.au%2Fpractice%2Fsole-practice-manager-vs-cch-ifirm%2F), [TaxDome](https://www.google.com/search?q=https%3A%2F%2Ftaxdome.com%2Fcch-ifirm-vs-taxdome)) plus documented November 2026 AU Cloud Tax bugs—including browser-locale date validation failures forcing English/US workarounds and an 18 November 2026 ATO PLS degradation ([WK Known Issues](https://www.google.com/search?q=https%3A%2F%2Fwww.wolterskluwercommunity.com%2Fs%2Farticle%2FWhat-are-the-known-issues-for-Cloud-Tax-AU), [CCH iFirm Status](https://www.google.com/search?q=https%3A%2F%2Fwww.wolterskluwercommunity.com%2Fs%2Fcch-ifirm-status)).

### GovReports: Low-cost lodgment pipe, not a practice platform

[GovReports](https://www.google.com/search?q=https%3A%2F%2Fwww.govreports.com.au%2Ftax-agent) competes well on entry price (A$348/yr + PAYG, or A$636–$3,528/yr + A$13.17/mo extra users) and added [ATOChecks](https://www.google.com/search?q=https%3A%2F%2Fblog.govreports.com.au%2Fgovreports-new-releases-february-2026%2F) and an [FYI Docs integration](https://www.google.com/search?q=https%3A%2F%2Fsupport.fyi.app%2Fhc%2Fen-us%2Farticles%2F56294391951385-Announcing-the-integration-with-GovReports-Australia-only) in early 2026. Structurally, however, it remains a form-lodgment gateway: no native electronic working papers, no SPFR engine, no deterministic Div 7A/CGT/HP calculators, no AUSTRAC Tranche 2 AML/CTF suite, and no AI or agentic layer ([LodgeiT GovReports Analysis](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Farticles%2Fgovreports-review-a-comparative-analysis-with-lodgeit-for-australian-tax-lodgment%2F)).

## Credibility guardrails before publishing

Two credibility boundaries must be respected on the recrafted `/advantage/` page so technical partners and tax agents trust every claim on inspection:

- **Distinguish live integrations from planned ecosystem partnerships:** Live API ingestion covers Xero, QBO, and MYOB (plus Excel/LSU and BGL Simple Fund 360 XML import). However, BGL’s official documentation (updated 2 November 2026) explicitly states [CAS 360 does not integrate with LodgeiT](https://www.google.com/search?q=https%3A%2F%2Fsupport.cas360.com%2Fhc%2Fen-au%2Farticles%2F50071124656781-Which-software-does-CAS-360-integrate-with), and neither NowInfinity nor Class has a native integration yet. Frame ASIC corporate compliance (BGL CAS 360, NowInfinity) and SMSF (BGL, Class) accurately as **open-ecosystem alignment via the LodgeiT Clients API**, not live two-way integrations.
- **Keep AI and TPB(GS) 55/2026 claims razor-accurate:** Never describe Tax Genii as “certified”, “guaranteed”, “TPB-compliant”, or “fully deterministic.” LodgeiT’s 23 MCP calculators and 6-check SBRM engine keep LLMs completely out of the calculation path; for [Tax Genii](https://lodgeit.net.au/taxgenii/), state the exact boundary: *for Division 36 losses of resident individuals, figures come from LodgeiT’s rules engine, under practitioner review; everything else is AI reasoning over retrieved law, with citations* ([AI that calculates](https://lodgeit.net.au/ai-that-calculates/)).

| Ecosystem Partner | Status (Nov 2026) | Verified Mechanism & Public Messaging Rule |
| :--- | :--- | :--- |
| Xero & QuickBooks Online | **Live API + GL Detail** | Pulls P&L, Balance Sheet structures, comparative years, and detailed GL for Working Papers, SPFR, and Tax ([Integrations](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Fintegrations%2F)). Note: depreciation journal write-back is “coming soon”. |
| MYOB Business / AccountRight | **Live API + File Upload** | Live BS/P&L sync + desktop file upload; GL detail “in due course”; 1 Sep 2026 MYOB auth requires file Administrator approval ([Sep 2026 Update](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Fupdates%2Faccounting-depreciation-compare-with-amendments-and-myob-connection-changes%2F)). |
| BGL Simple Fund 360 & Simple Invest 360 | **Live XML / File Import** | Import validated SMSF Annual Return XML from Simple Fund 360 (2022FY+) for ATO lodgment ([BGL SF360 Guide](https://www.google.com/search?q=https%3A%2F%2Fhelp.lodgeit.net.au%2Fsupport%2Fsolutions%2Farticles%2F60000889457-import-smsf-annual-return-from-bgl-simplefund-360)); file upload for Simple Invest 360. |
| BGL CAS 360, NowInfinity & Class | Open Ecosystem Roadmap | No native integration today ([CAS 360 Docs](https://www.google.com/search?q=https%3A%2F%2Fsupport.cas360.com%2Fhc%2Fen-au%2Farticles%2F50071124656781-Which-software-does-CAS-360-integrate-with)). Position honestly as specialist partners LodgeiT intentionally does not compete with, supported via open API architecture. |

> “AI reads, routes and explains. Engines compute and prove. People approve.”  
> — LodgeiT’s core deterministic thesis ([lodgeit.net.au/ai-that-calculates/](https://lodgeit.net.au/ai-that-calculates/)), currently invisible on `/advantage/` and `/for-accountants/`.

## Recrafted page blueprint: `lodgeit.net.au/advantage/`

*Complete, publish-ready copy and section architecture designed to replace the current 180-word `/advantage/` page. Every claim is grounded in live November 2026 capabilities, verified competitor economics, and TPB(GS) 55/2026 accuracy guardrails.*

### Hero Section

**H1:** The compliance infrastructure built for multi-entity Australian practices—not ledger lock-in.

**Subheadline:** Pull live financials from Xero, QuickBooks Online, MYOB, BGL, or Excel into one canonical compliance platform. Replace fragile four-app sync meshes, per-seat tax penalties, and black-box AI guesses with unlimited-seat economics and deterministic statutory engines.

- **Primary CTA:** Start free (no card required)
- **Secondary CTA:** Compare 10-seat stack TCO
- **Trust line:** ISO 27001:2022 · ATO Tier 1 DSP · AWS Sydney · Unlimited users & clients on every plan

### Pillar 1: Ledger-agnostic by design

*Single client ledger ingestion. Zero proprietary GL.*

**Headline:** Keep your clients on the bookkeeping ledger they love—stop paying a ledger tax on dormant entities.

LodgeiT does not force your practice onto a proprietary general ledger. We embrace the single client ledger model: your trading SMEs stay on Xero, QuickBooks Online, or MYOB for daily bank feeds, while LodgeiT pulls their live Profit & Loss and Balance Sheet structures via API—plus detailed General Ledger transactions from Xero and QBO—straight into our internal taxonomy. For legacy or non-API books (Reckon, BGL Simple Invest 360, HandiLedger, MAS, or spreadsheets), import via Excel or the LodgeiT Smart Excel Utility without paying A$7/month per dormant family trust or holding company.

**One import, three outputs:** Classify accounts once to populate Electronic Working Papers, Special Purpose Financial Reports (SPFRs), and cross-filled ATO tax returns simultaneously—backed by bitemporal ATO Integrated Account validators (tracking both process and effective dates), our True Balance Validator, Cash-vs-Accrual GST Trade Analyser, and autofilled Share Register & Franking Account.

**Proof links:** [SPFRs](https://lodgeit.net.au/statutory-financial-reports-statements-spfr/) · [Working Papers](https://lodgeit.net.au/electronic-accounting-working-papers/) · [Reconciliation Tools](https://lodgeit.net.au/reconciliation-tools/) · [All Functionality](https://lodgeit.net.au/functionality/)

### Pillar 2: One canonical Master of Record

*Built for family groups, trusts & agentic visibility.*

**Headline:** End four-way sync drift before it breaks your practice—and your AI workflows.

Bolting Karbon, FYI Docs, and Ignition onto a 2012 WorkflowMax database creates split-brain client records, blanked custom fields, overnight WIP washup hacks, and duplicate contacts whenever one director’s email spans ten trusts and companies. Worse, you cannot run reliable AI agents over fragmented, conflicting databases.

LodgeiT is engineered around a single canonical Master of Record for groups, entities, contacts, corporate trusteeships, beneficiaries, and team permissions—exposed via the [LodgeiT Clients API](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Fupdates%2Fthe-lodgeit-clients-api-is-now-in-public-preview%2F). Prospects captured in ClientRelay stay quarantined until verified and counter-signed, preventing unverified leads from polluting your compliance database. When agentic workflows run across your stack, they inherit deterministic, role-scoped visibility—never guessing which entity an email belongs to or leaking partner-only fee threads into compliance jobs.

### Pillar 3: End-to-end engagement & AUSTRAC Tranche 2 AML/CTF

*Proposals, zero-login forms, legal docs & CDD in one surface.*

**Headline:** Replace four client portals with one frictionless intake-to-lodgment loop.

Clients shouldn’t juggle separate logins for proposals, questionnaires, e-signing, and ID checks. Through ClientRelay and LodgeiT, your firm sends multi-entity family-group proposals with APES 305 engagement letters and Stripe card or Australian bank direct debit ($0–$99.95/mo by active engagements), collects information via free, unlimited, conditional mobile forms requiring zero client login, and auto-generates trust-aware legal minutes and deeds ($6.90/doc) straight from your entity graph.

For Australia’s 1 July 2026 AUSTRAC Tranche 2 AML/CTF regime, run pay-per-check eKYC, DVS, PEP/sanctions (~$5.50/person ex GST, no subscription), ASIC company checks, multi-level UBO tracing, and bulk book verification with downloadable timestamped evidence—expanding into full firm-level risk rollups, AMLCO role controls, staff training, PDD, SMR tracking, and AUSTRAC Annual Compliance reporting. *(Note: align final sentence with production launch date of the Firm Compliance module.)*

**Proof links:** [Engage & Get Paid](https://lodgeit.net.au/engage-and-get-paid/) · [Client Forms](https://lodgeit.net.au/client-forms/) · [KYC & AML Checks](https://lodgeit.net.au/kyc-aml-checks/) · [Legal Documents](https://lodgeit.net.au/legal-document-template/)

### Pillar 4: Deterministic over probabilistic & file-over-app AI

*Zero language models in the calculation path.*

**Headline:** AI reads, routes, and explains. Deterministic engines compute and prove. Practitioners approve.

Probabilistic chatbots guess numbers—and a plausible wrong tax figure is a professional liability under TPB(GS) 55/2026. LodgeiT separates language reasoning from statutory maths. Our 23 live deterministic calculators (Division 7A, 19 FBT categories, AASB 116 Depreciation, Hire Purchase) run in Prolog and Python over open REST and Model Context Protocol (MCP) endpoints—returning SHA-256 hashes of the exact statutory rate tables consumed, explicit rounding policies, and typed refusals whenever an input falls outside scope. Fifteen practitioner-funded review bounties tie published code versions directly to independent CA/CTA/CPA/IPA sign-off.

Our [SBRM accounting engine](https://lodgeit.net.au/sbrm/) applies the same file-over-app discipline to financial statements: operating strictly on exported files without mutating live ledgers, it runs six mathematical articulation checks with zero plugs and pinpoints exact unbalanced journal IDs. And in [Tax Genii](https://lodgeit.net.au/taxgenii/), for Division 36 losses of resident individuals, figures come from LodgeiT’s rules engine under practitioner review; everything else is AI reasoning over retrieved legislation, with citations.

**Proof links:** [AI that calculates](https://lodgeit.net.au/ai-that-calculates/) · [Calculator Constellation](https://lodgeit.org/calculators.html) · [SBRM Engine](https://lodgeit.net.au/sbrm/) · [Tax Genii](https://lodgeit.net.au/taxgenii/)

### Pillar 5: Open specialist ecosystem

*Best-of-breed compliance, never a bloated roll-up.*

**Headline:** We focus on tax, working papers, reporting, and intake—and stay open where specialists lead.

Legacy roll-ups acquire competing products and leave firms trapped maintaining seven disconnected databases under multi-year contracts. LodgeiT stays focused on being the sharpest compliance and practice hub in Australia. Today, you can import validated SMSF Annual Return XML directly from BGL Simple Fund 360 and financials from BGL Simple Invest 360 alongside live Xero, QBO, and MYOB feeds. Where specialist platforms lead—BGL CAS 360 and NowInfinity for ASIC corporate compliance, and BGL and Class for SMSF administration—our open Clients API architecture is designed to work alongside them rather than lock you into a mediocre clone.

### Pillar 6: Unlimited-seat economics

*Pay for lodgment outcomes, never for hiring staff.*

**Headline:** Stop paying three separate per-seat subscriptions every time your firm hires an accountant.

Incumbent stacks tax your headcount repeatedly—up to A$184/seat/month across Karbon, FYI Pro, and Xero Workpapers Plus before adding proposals, e-signing, or dormant Xero Ledgers. Every LodgeiT plan includes **unlimited users, unlimited clients, and unlimited basic financial reports**—from A$120/yr (Nano) and A$660/yr (Starter) up to A$3,500/yr (Standard, 1,125 forms) and A$7,300/yr inc GST (Growth, 2,500 forms), plus eligible QuickBooks ProAdvisor plans. Grow your team without triggering a software tax.

**Final CTA Band:** Ready to retire your XPM sync tax and legacy roll-up contracts? Start free · Book a 20-minute architecture walkthrough · [See transparent pricing](https://lodgeit.net.au/pricing/)

## Sources

1. [Lodgeit for accountants — current positioning & pricing overview](https://lodgeit.net.au/for-accountants/)
2. [Lodgeit — current /advantage/ page](https://lodgeit.net.au/advantage/)
3. [Lodgeit — Engage and Get Paid (ClientRelay)](https://lodgeit.net.au/engage-and-get-paid/)
4. [Lodgeit — Client Forms (ClientRelay)](https://lodgeit.net.au/client-forms/)
5. [Lodgeit — KYC & AML Checks (ClientRelay)](https://lodgeit.net.au/kyc-aml-checks/)
6. [Lodgeit — Legal Document / Template](https://lodgeit.net.au/legal-document-template/)
7. [Lodgeit — Statutory Financial Reports (SPFR)](https://lodgeit.net.au/statutory-financial-reports-statements-spfr/)
8. [Lodgeit — Platform Functionality](https://lodgeit.net.au/functionality/)
9. [Lodgeit — Electronic Accounting Working Papers](https://lodgeit.net.au/electronic-accounting-working-papers/)
10. [Lodgeit — Reconciliation Tools & Validators](https://lodgeit.net.au/reconciliation-tools/)
11. [LodgeiT Labs — Calculator Constellation (MCP & REST)](https://lodgeit.org/calculators.html)
12. [Lodgeit — AI that calculates (23 calculators, bounties & Tax Genii scope)](https://lodgeit.net.au/ai-that-calculates/)
13. [Lodgeit — SBRM Accounting Engine](https://lodgeit.net.au/sbrm/)
14. [Lodgeit — Tax Genii](https://lodgeit.net.au/taxgenii/)
15. [LodgeiT.org — Why L402, not x402 (file-over-app substrate)](https://www.google.com/search?q=https%3A%2F%2Flodgeit.org%2Fblog%2F2026-07-01-why-l402-not-x402%2F)
16. [Lodgeit — 2026 Pricing & Unlimited Users](https://lodgeit.net.au/pricing/)
17. [Lodgeit Help — Changes to LodgeiT pricing from 1 October 2026](https://help.lodgeit.net.au/support/solutions/articles/60001647539-changes-to-lodgeit-pricing-from-1-october-2026)
18. [Lodgeit — Integrations](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Fintegrations%2F)
19. [Lodgeit Updates — LodgeiT Clients API public preview (Oct 2026)](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Fupdates%2Fthe-lodgeit-clients-api-is-now-in-public-preview%2F)
20. [Lodgeit Updates — Sep 2026 MYOB connection \& depreciation changes](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Fupdates%2Faccounting-depreciation-compare-with-amendments-and-myob-connection-changes%2F)
21. [Lodgeit Help — Import SMSF annual return from BGL Simple Fund 360](https://www.google.com/search?q=https%3A%2F%2Fhelp.lodgeit.net.au%2Fsupport%2Fsolutions%2Farticles%2F60000889457-import-smsf-annual-return-from-bgl-simplefund-360)
22. [BGL CAS 360 Support — Software integration matrix (Nov 2026)](https://www.google.com/search?q=https%3A%2F%2Fsupport.cas360.com%2Fhc%2Fen-au%2Farticles%2F50071124656781-Which-software-does-CAS-360-integrate-with)
23. [The Access Group AU — Accounting Practices product portfolio](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Faccounting-practices%2F)
24. [The Access Group — Acquisition of Reckon Accountants Group (APS/Elite)](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Fabout%2Fnews%2Fthe-access-group-acquires-reckon-accountants-group%2F)
25. [The Access Group — FrankieOne / EngageAML partnership (May 2026)](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Fabout%2Fnews%2Fthe-access-group-teams-up-with-frankieone-to-deliver-bank-grade-aml-ctf-infrastructure-to-australian-accountants%2F)
26. [The Access Group — Access Accountants Evo \& Zap Data Hub](https://www.google.com/search?q=https%3A%2F%2Fwww.theaccessgroup.com%2Fen-au%2Fproducts%2Faccess-accountants%2F)
27. [Reddit r/AustralianAccounting — APS-to-Access Cloud \& HandiSoft feedback (Nov 2026)](https://www.google.com/search?q=https%3A%2F%2Fwww.reddit.com%2Fr%2FAustralianAccounting%2Fcomments%2F1xnfku4%2Fanyone_here_uses_access_handisoft_access_group%2F)
28. [MYOB — Practice Compliance product tiers](https://www.google.com/search?q=https%3A%2F%2Fwww.myob.com%2Fau%2Faccountants-and-bookkeepers%2Fproducts%2Fpractice-compliance)
29. [MYOB Support — AE/AO 2026.0 Release Notes](https://www.google.com/search?q=https%3A%2F%2Fpractice-support.myob.com%2Fpsinstall%2Fmyob-ae-ao-release-notes-2026-0-5-4-58-australia)
30. [MYOB — Partner Program Terms (Status Credit freeze Nov 2025)](https://www.google.com/search?q=https%3A%2F%2Fwww.myob.com%2Fau%2Flegal%2Fpartner-program-terms)
31. [MYOB Support — Known Issues in MYOB Practice Tax (2026)](https://www.google.com/search?q=https%3A%2F%2Fwww.myob.com%2Fau%2Fsupport%2Fmyob-practice%2Ftax%2Fknown-issues-in-myob-practice-tax)
32. [Wolters Kluwer AU — CCH iFirm Practice Management \& modules](https://www.google.com/search?q=https%3A%2F%2Fwww.wolterskluwer.com%2Fen-au%2Fsolutions%2Ftax-and-legal%2Fpractice-management-software)
33. [Wolters Kluwer Community — Known Issues for Cloud Tax AU (Nov 2026)](https://www.google.com/search?q=https%3A%2F%2Fwww.wolterskluwercommunity.com%2Fs%2Farticle%2FWhat-are-the-known-issues-for-Cloud-Tax-AU)
34. [Wolters Kluwer — CCH iFirm AU Status Page (Nov 2026)](https://www.google.com/search?q=https%3A%2F%2Fwww.wolterskluwercommunity.com%2Fs%2Fcch-ifirm-status)
35. [GovReports — Tax Agent plans \& pricing](https://www.google.com/search?q=https%3A%2F%2Fwww.govreports.com.au%2Ftax-agent)
36. [Lodgeit — GovReports comparative analysis](https://www.google.com/search?q=https%3A%2F%2Flodgeit.net.au%2Farticles%2Fgovreports-review-a-comparative-analysis-with-lodgeit-for-australian-tax-lodgment%2F)
37. Internal attached references (November 2026): *Xero Stack Competitive Battlecard*, *Xero Tax Firm Ecosystem Audit*, *AML/CTF Walkthrough Transcript*, *Client Sync Alignment for Toshiaki*, and *Cross-Stack Agentic Architecture ADRs (ADR-001 to ADR-003)*.
