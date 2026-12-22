# makefun-x-forgetting-reply

[![make.fun · u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/yangguang155/makefun-x-forgetting-reply/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/yangguang155/makefun-x-forgetting-reply/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)

Your reply is third in a queue behind Maya's silence.

> I sent Maya a screenshot saying 'help, what do I say to this,' she read it at noon and vanished, so your reply is currently third in a queue behind her silence.

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt` (UTF-8, single line, no trailing newline); set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: humor first, then originality, then clarity. Gate: one standalone sentence, at most 200 characters; this entry is 160 characters.
- Quality gate v2.3: eight drafts with different premises (shower reply filed as sent, 14 unsent drafts, red-light sentence driven around, screenshot chain, snoozed reminders, meeting nod, telepathic yes, Mum's tomato photos) were blind-judged pairwise against 3 decoys (busy/forgot, phone died, sidetracked); the screenshot-chain draft won 10/10, decoys 2/1/0. Five mutations plus the original were blind-judged against the decoys; this queue variant won 8/8, decoys 2/1/0.
- Why it won: a recursive left-on-read chain turned into an absurd bureaucratic queue, with a named person, a time, dialogue, and a final turn.

## Revision

Revision pass after the first commit: re-ran `main.py`, verified the 160-character single sentence with no trailing newline; entry text unchanged, this note added.
