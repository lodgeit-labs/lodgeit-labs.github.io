# Verdict form: Bounty #18 (Division 35, version 1.0)

Fill in the block below and return this file, as the .md, attached to an email to support@lodgeit.net.au. Add any prose you like in the email. Leave a field blank rather than guess.

```yaml
bounty: 18
version: "1.0"
file_sha256: 000d5e196475989f8489f7dac4b92f22bbc94559c30bce44a3f1e3d566177e75

reviewer:
  name:            # as you want it in the registry, or leave blank
  display: named   # named | initialled | anonymous
  credential:      # e.g. CA, CPA, CTA, LLB, registered tax agent
  hours:

verdict:           # ACCEPT | FIX | REJECT
# ACCEPT: the file states the law correctly for its declared scope.
# FIX:    one or more rules misstate the law or misbehave; findings below.
# REJECT: the approach or scope is wrong; a fix would not make it right.

summary: >
  Two or three sentences in your own words.

# Q1  Did every comment that names a subsection state it correctly?
#     List any that did not under findings.
q1_comments_state_the_law:      # yes | no | partly

# Q2  Did every rule do what its comment says?
q2_rules_match_comments:        # yes | no | partly

# Q3  Which scenarios did you trace by hand (at least three)? Did the
#     expected figures follow from the Act?
q3_scenarios_traced: []         # e.g. [B4, H2, H3]
q3_comment: >

# Q4  Assumptions the file relies on that a practitioner would want stated.
q4_assumptions: >

# Q5  At least two fact patterns of your own. Try to make the file give a
#     plausible figure that is wrong. We run them and send you the result.
q5_fact_patterns:
  - facts: >
    expected: >
    provisions: >
  - facts: >
    expected: >
    provisions: >

# Q6  Anything it should refuse and doesn't, or answers when a fact is missing?
q6_refusals: >

# Q7  Which provisions did you read yourself? Did you use AI, and for what?
q7_provisions_read: >
q7_ai_use: >

# Q8  Is anything declared out of scope that makes the file unusable for the
#     ordinary sole trader?
q8_scope: >

findings:
  - id: F1
    rule: ""             # the rule's first line
    subsection: ""       # e.g. s 35-15(2)
    grade:               # 1 wrong figure | 2 silent assumption | 3 wrong refusal or answer | 4 test, comment or document
    text: >
      What is wrong and what it should say.
    fact_pattern: >
      Optional: facts that show it.

answers_to_04_questions:
  Q1: >                  # needed
  Q2: >                  # needed
  Q3: >
  Q4: >
  Q5: >                  # needed
  Q6: >
  Q7: >
  Q8: >
  Q9: >
  Q10: >
  Q11: >

attestation: >
  I may have used AI tools to research or discuss the legislation. The verdict,
  findings and fact patterns above are my own professional judgement, and I have
  read the provisions I rely on.
signed:
date:
```

Notes on filling it in:

- **One finding per defect.** Two corrections to the same rule are two findings.
- **A question or a preference is not a finding**, but we want to hear it. Put it in the answers.
- **Your fee does not depend on the verdict** or on the number of findings.
- This is a review, not a signature. We are not asking you to put your name to the file as stating the law. That comes later, if at all, as a separate step on a revised file.
