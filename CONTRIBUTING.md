# Contributing

You can add a rule without touching the rest of the code.

1. Fork the repo and create a branch.
2. Copy `rentflags/rules/keys_by_mail.py` to a new file named after your rule.
3. Change every field. Give at least two `bad_examples` (must be flagged) and two `ok_examples` (must not be).
4. Run the tests: `python -m unittest discover tests`
5. Open a pull request saying where you've seen this pattern.

## What makes a good rule

- It catches one specific behaviour, not a type of person. Rules about nationality, names, accents or grammar will not be accepted.
- `why` is one or two plain sentences a worried student can understand.
- Severity is honest: `high` for behaviour that is rarely innocent, `low` for signs that only matter alongside others.

## Privacy

Never paste real names, phone numbers, emails or addresses. Rewrite examples in your own words.

Fixing a false alarm is as useful as adding a rule.
