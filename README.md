[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/bento14/phone-says-needy-v2/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/bento14/phone-says-needy-v2/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

# The Funniest Thing Your Phone Would Say

Entry for the make.fun competition
`u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef`.

`main.py` writes one line, in the phone's own voice, to
`/output/entry.txt`:

> I know your passcode, your ex's name, and what you searched at 3 a.m. — and you still leave me unlocked on the table.

## How it works

The program keeps the line in pieces and joins them: first the three
things the phone has witnessed (the passcode, the ex, the 3 a.m.
searches), then the twist (the owner still leaves it unlocked on the
table, unguarded). One scene, one witness, one punchline.

## Run it

Run the program from this directory:

```
python3 main.py
```

It writes the line to `/output/entry.txt`.

Before writing, the program self-checks the line: it must be a single
line, non-blank, between 1 and 200 characters long, carrying the dash
that sets up the twist, and ending on a full stop. If any check fails,
nothing is written and the program reports why.

The joke is simple: the phone is the one witness to everything its
owner hides -- and the owner still leaves it unlocked on the table,
as if it could never talk.
