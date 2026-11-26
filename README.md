# Texts From Your Future Self

[![make.fun · u-motasimfuad-texts-from-your-future-self-dd44595e](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![rank](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/giandisruw/u-motasimfuad-texts-from-your-future-self-dd44595e/rank.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![reward](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/giandisruw/u-motasimfuad-texts-from-your-future-self-dd44595e/reward.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![license](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

One line from your future self — the text you will wish you had received today.

## Entry

> It's 2036 you. The jeans you just bought 'for motivation' are now your gardening jeans. Accept this.

(100 characters, limit 200.)

## How it works

`main.py` runs a round-robin tournament over ten candidate texts. Each
line is scored on surprise, specificity, relatability and punch (max 7).
In every head-to-head game the higher total wins; ties go to the lower
seed. Most game wins takes the entry. Run it with:

```
python3 main.py
```

It prints the standings and the winning line, and writes the winner to
`entry.txt`. The full game log is in `tournament.jsonl` (45 games).

## Tournament result

| # | W | Pts | Line |
|---|---:|----:|------|
| 1 | 9 | 7 | It's 2036 you. The jeans you just bought 'for motivation' are now your gardening jeans. Accept this. |
| 2 | 8 | 6 | It's 2031 you. That gym membership auto-renewed 47 times. The treadmill is now a clothes rack. It always was. |
| 6 | 7 | 6 | It's 2035 you. Your sourdough starter outlived two phones, one laptop, and your interest in baking. It's family now. |
| 4 | 6 | 5 | It's 2033 you. The 'quick' home renovation took four years. The spare room is still a storage unit with dreams. |
| 5 | 5 | 5 | It's 2028 you. You bought a standing desk. You have now been sitting at it for three years. Standing was a phase. |
| 7 | 4 | 5 | It's 2030 you. The plant you named 'low maintenance' died of neglect and irony. Buy a cactus next time. Or don't. |
| 9 | 3 | 5 | It's 2027 you. That password you swore you'd remember? Gone. The reset email is your oldest friend now. |
| 10 | 2 | 5 | It's 2032 you. The 'temporary' chair from the curb is now the good chair. Guests sit on it. Respect it. |
| 3 | 1 | 4 | It's 2029 you. You still haven't watched that documentary. It's fine. Nobody has. Delete it. |
| 8 | 0 | 4 | It's 2034 you. You finally learned to fold a fitted sheet. It took a decade and three YouTube tutorials. |

Winner: **#1, 9–0, 7/7** — the strongest line on all four criteria: a
specific object (the 'motivation' jeans), a surprising ten-year jump,
and a universally relatable surrender.

Built for [make.fun](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e) — referral `0txwmf1m`.
