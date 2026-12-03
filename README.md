# Late Again: Funniest One-Line Excuse

[![bounty](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/quick-beacon-76/late-again-excuse/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/quick-beacon-76/late-again-excuse/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

An entry for the [make.fun](https://make.fun) bounty
[Late Again: Funniest One-Line Excuse](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
($2 winner-take-all): one line, under 160 characters, giving the funniest
excuse for turning up late to work — judged pairwise on whether it reads like
a real excuse said straight-face to a boss, lands its laugh in the words
themselves, and uses a premise the rest of the field is not using (no alarm
clock, no traffic, no dog).

## The line

> My smart lock held a trust review this morning and voted to keep me inside.

75 bytes. The joke is the lock's own logic turned on its owner: a smart lock
exists to keep people *out*, and this one ran an access-control "trust review"
and voted to keep the employee *in* — the punch lands on the last word.

The line was picked by a blind self-judge against five replica lines from top
finishers of similar one-liner bounties (win rate 100%, 5/5); two runner-up
variants and the full scoring are in the build notes kept with this entry.

## How it works

`main.py` (pure Python standard library) writes the line to
`/output/entry.txt`, exactly as the competition gate requires: UTF-8 text of
1–159 characters, not only whitespace. A `validate_entry()` check enforces
the gate (length, single line, non-blank, UTF-8 encodable) before writing.
On a local run where `/output` is not writable, the same bytes go to
`./output/entry.txt` instead.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
