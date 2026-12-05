#!/usr/bin/env python3
"""Update bounties/index.html status badges + intro line from bounties/registry/index.yml.

Idempotent by design: re-running produces the same output. Future bounty rounds
cost one registry row + one re-run of this script (no hand-editing HTML).

Kept dependency-free (matches _build_pages.py posture).
"""
import re
from pathlib import Path
from _build_pages import load_registry  # reuse the loader

BOUNTIES_DIR = Path(__file__).parent
INDEX = BOUNTIES_DIR / "index.html"

# 10 canonical bounty ids in order
BOUNTIES_ORDERED = [
    "bounty-01-div7a-minimum-yearly-repayment",
    "bounty-02-depreciation-effective-life",
    "bounty-03-instant-asset-write-off",
    "bounty-04-small-business-general-pool",
    "bounty-05-fbt-car-statutory-vs-operating",
    "bounty-06-fbt-car-parking",
    "bounty-07-hire-purchase-interest-apportionment",
    "bounty-08-cgt-sb-15-year-exemption",
    "bounty-09-cgt-active-asset-test",
    "bounty-10-psi-attribution",
]


def render_status_pill(status):
    if status == "PAID & REVIEWED":
        return (
            '<span class="text-emerald-400 bg-emerald-400/10 border border-emerald-400/20 '
            'px-2.5 py-0.5 rounded-full text-[10px] uppercase tracking-wider font-semibold font-mono ml-2">'
            'PAID &amp; REVIEWED</span>'
        )
    return (
        '<span class="text-slate-400 bg-slate-700/30 border border-slate-600/40 '
        'px-2.5 py-0.5 rounded-full text-[10px] uppercase tracking-wider font-semibold font-mono ml-2">'
        'IN PROGRESS</span>'
    )


def main():
    registry = load_registry()
    html = INDEX.read_text(encoding="utf-8")

    # Update intro line (per PR-B directive). Migrate whichever prior variant is live.
    old_intros = [
        "Ranked by effort and prize. Bounty #1 is live and dispatched. Bounties #2&ndash;#10 open for applications from today.",
        (
            "Reviews are published in full, with hash receipts. "
            "See the <a href=\"/bounties/registry/index.yml\" class=\"text-lodgeit-light hover:text-white underline font-mono\">registry index</a> "
            "for the append-only ledger. Two bounties (#3 IAWO, #8 CGT SB 15-year) remain open for reviewers."
        ),
    ]
    new_intro = (
        "Reviews are published in full, with hash receipts. "
        "See the <a href=\"/bounties/registry/index.yml\" class=\"text-lodgeit-light hover:text-white underline font-mono\">registry index</a> "
        "for the append-only ledger. One bounty (#3 IAWO) remains open for reviewers."
    )
    for old_intro in old_intros:
        if old_intro in html:
            html = html.replace(old_intro, new_intro)

    # For each bounty, inject a status pill after the BOUNTY #NN span.
    # The pattern in each card is:
    #   <span class="text-lodgeit-light font-mono text-xs font-bold">BOUNTY #NN</span>
    # We insert the pill immediately after that span, inside the same flex row.
    changes = 0
    for bounty_id in BOUNTIES_ORDERED:
        num = bounty_id.split("-")[1]  # "01".."10"
        in_registry = bool(registry.get(bounty_id))
        status = "PAID & REVIEWED" if in_registry else "IN PROGRESS"

        # Match against the specific card by anchoring on the bounty href
        card_href = f'href="/bounties/{bounty_id}/"'
        card_pos = html.find(card_href)
        if card_pos < 0:
            print(f"  MISS: card for {bounty_id} not found")
            continue

        # Find the "BOUNTY #NN" span *after* this href
        span_pat = f'<span class="text-lodgeit-light font-mono text-xs font-bold">BOUNTY #{num}</span>'
        span_pos = html.find(span_pat, card_pos)
        if span_pos < 0:
            print(f"  MISS: BOUNTY #{num} span not found after card href")
            continue

        # A pill is whatever <span ...>TEXT</span> sits immediately after the
        # "BOUNTY #NN" span — keyed on POSITION, not on colour class. Matching by
        # class was the #03 duplicate-badge defect: that card carried the same pill
        # under a third spelling (text-green-400 bg-green-400/10) the pattern did not
        # know, so the script inserted a second pill instead of replacing the first.
        after_span = span_pos + len(span_pat)
        lead = html[after_span:after_span+400]
        m = re.match(r'[ \t]*(<span class="[^"]*"[^>]*>([^<]*)</span>)', lead)
        existing_text = None
        if m:
            existing_text = m.group(2).replace("&amp;", "&").strip()

        # Refuse, never guess. The registry has no verdict entry for this bounty but
        # the card already shows a non-default status: #03, whose badge was set by
        # instruction on 2026-11-12 (page-change A8) while the registry row was
        # deferred and never written. Do not silently downgrade the page — say so and
        # leave the bytes untouched until the ledger question is settled.
        if not in_registry and existing_text and existing_text != "IN PROGRESS":
            print(
                f"  SKIP: {bounty_id} card shows '{existing_text}' but the registry has no "
                f"verdict entry — leaving it (bounty-factory/README.md \u00a75 defect C)"
            )
            continue

        pill = render_status_pill(status)
        if m:
            start = after_span + m.start(1)
            end = after_span + m.end(1)
            if html[start:end] == pill:
                continue  # already correct: no write, no churn
            html = html[:start] + pill + html[end:]
            changes += 1
            print(f"  UPDATE: {bounty_id} -> {status}")
            continue

        html = html[:after_span] + pill + html[after_span:]
        changes += 1
        print(f"  INSERT: {bounty_id} -> {status}")

    INDEX.write_text(html, encoding="utf-8")
    print(f"\nTotal changes: {changes}")


if __name__ == "__main__":
    main()
