# rentflags

Paste in a rental listing or a landlord's message and see common scam warning signs, with the reason each one matters. Made with students in mind.

Plain Python 3.11+, no dependencies, and nothing you check leaves your computer.

## Try it

Run this from the project folder:

```
python -m rentflags examples/suspicious.txt
```

For scripts, run `python -m rentflags --json examples/suspicious.txt` or pipe
text into `python -m rentflags --json`. Each object in the array contains
`id`, `title`, `severity`, `matched` and `why`, most serious first.
An empty array means no rule matched. It does not prove the listing is safe.

Or use it in code:

```python
from rentflags import check

for flag in check("I am out of the country but I will mail you the keys."):
    print(flag.rule.severity, flag.rule.title)
```

## What it can't do

rentflags matches known phrases. It can miss scams, and it can flag honest landlords. It can also flag a listing that *warns* about scams. A clean result does not mean a listing is safe: see the place, confirm who owns it, and don't pay under pressure.

## Add a rule

Each rule is one small file, and its examples are its tests. If you've seen a scam pattern we don't catch, see [CONTRIBUTING.md](CONTRIBUTING.md). First-time contributors are welcome.

## License

MIT
