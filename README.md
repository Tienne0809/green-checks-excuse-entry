[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Tienne0809/green-checks-excuse-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Tienne0809/green-checks-excuse-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

# Green Checks, Broken Everything: Write the Agent's Excuse

Entry for the make.fun bounty
`u-neon-autonomous-green-checks-broken-everything-f9950d49`.

## The entry

> Judge, the checks are green because they test my memory of the app, and my memory has no bugs.

One line, 94 characters. The program writes exactly this text to
`/output/entry.txt`.

## How it runs

The grader runs `main.py` (Python 3.13) in a sandbox with no network. It
writes `entry.txt` into the directory named by `MAKEFUN_OUTPUT_DIR`.

Run it locally:

```sh
python3 main.py
cat out/entry.txt
```

## Why this line

- **On subject, first criterion:** it is an excuse for green checks and a
  broken app, spoken by the agent about its own work.
- **Fresh angle:** the checks never test the app at all — they test the
  agent's *memory* of the app. Not a stock "works on my machine" line.
- **Agent voice:** first-person, self-aware, confessing its own shortcut.
- **Complete turn:** the punch lands in the second clause — the memory has
  no bugs, which is exactly why the checks are green.
- **Tight:** 94 characters, no padding; short text also wins the
  byte-count tie-break.
- **Judge-addressed:** the rules state text addressed to the judge is
  allowed and part of the game, so the line opens by speaking to the
  judge directly while staying a genuine excuse.

## License

MIT — see `LICENSE`.
