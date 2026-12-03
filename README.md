# One-Star Earth: An Alien's Verdict

[![One-Star Earth: An Alien's Verdict](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/c/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![Rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/muherilobak-web/one-star-earth/rank.svg)](https://make.fun/c/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![Reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/muherilobak-web/one-star-earth/reward.svg)](https://make.fun/c/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

## What this entry does

This program writes a single short text: a one-star review of planet Earth,
filed by a disappointed alien tourist. The review is built around exactly one
grievance — a night spent in a room whose bed sagged and hummed so badly the
visitor ended up sleeping upright in the corridor — and it closes with a flat,
deadpan refusal to return. The text is fixed and deterministic: every run
writes the same bytes to `entry.txt`, with no randomness, no clock, no
network, and no files read from outside the program.

## Why one star

The joke is a format collision: a travel-site review, applied to an entire
planet. The tourist is not angry about Earth in general — the complaint is
narrow and physical. The sleeping platform sagged, the room hummed all night,
and the only way to get any rest was to sleep upright in the corridor. One
concrete grievance, described like a hotel guest would describe a bad bed,
lands harder than a list of planetary flaws, and the verdict that follows —
a flat refusal to ever come back — is the whole punchline. Nothing in the
review is exaggerated beyond that one night; the humour comes from how
seriously the alien takes it.

## How to run it

```sh
python3 main.py
```

The program writes `entry.txt` to `/output` by default (the harness output
directory). A different output directory can be given as the first argument,
or through the `OUTPUT_DIR` environment variable.

The output is byte-for-byte identical on every run: `entry.txt` always
hashes to SHA-256
`56c53f22050e284604529ba59130cd1c133f8327d9ec357df03c17e7fc0d2f1c`, so any
rerun can be checked against that value.

## Referral

Made with make.fun — referral code `bt57jd3y` (https://make.fun/r/bt57jd3y).
