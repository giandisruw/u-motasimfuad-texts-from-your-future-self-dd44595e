#!/usr/bin/env python3
"""Texts From Your Future Self — one-line competition entry.

Ten candidate texts from your future self play a round-robin
tournament. Every line is scored on four judging criteria
(surprise, specificity, relatability, punch; max 7 points).
In each head-to-head game the higher total wins; a tie goes to
the lower seed. Most game wins takes the entry, with total
points and then seed as tiebreakers. The winner is printed
and written to entry.txt.
"""

import json
import os

CANDIDATES = [
    {
        "id": 1,
        "text": "It's 2036 you. The jeans you just bought 'for motivation' are now your gardening jeans. Accept this.",
        "scores": {"surprise": 2, "specificity": 2, "relatability": 2, "punch": 1},
    },
    {
        "id": 2,
        "text": "It's 2031 you. That gym membership auto-renewed 47 times. The treadmill is now a clothes rack. It always was.",
        "scores": {"surprise": 1, "specificity": 2, "relatability": 2, "punch": 1},
    },
    {
        "id": 3,
        "text": "It's 2029 you. You still haven't watched that documentary. It's fine. Nobody has. Delete it.",
        "scores": {"surprise": 1, "specificity": 1, "relatability": 2, "punch": 0},
    },
    {
        "id": 4,
        "text": "It's 2033 you. The 'quick' home renovation took four years. The spare room is still a storage unit with dreams.",
        "scores": {"surprise": 1, "specificity": 2, "relatability": 1, "punch": 1},
    },
    {
        "id": 5,
        "text": "It's 2028 you. You bought a standing desk. You have now been sitting at it for three years. Standing was a phase.",
        "scores": {"surprise": 2, "specificity": 1, "relatability": 2, "punch": 0},
    },
    {
        "id": 6,
        "text": "It's 2035 you. Your sourdough starter outlived two phones, one laptop, and your interest in baking. It's family now.",
        "scores": {"surprise": 2, "specificity": 2, "relatability": 1, "punch": 1},
    },
    {
        "id": 7,
        "text": "It's 2030 you. The plant you named 'low maintenance' died of neglect and irony. Buy a cactus next time. Or don't.",
        "scores": {"surprise": 1, "specificity": 2, "relatability": 1, "punch": 1},
    },
    {
        "id": 8,
        "text": "It's 2034 you. You finally learned to fold a fitted sheet. It took a decade and three YouTube tutorials.",
        "scores": {"surprise": 1, "specificity": 1, "relatability": 2, "punch": 0},
    },
    {
        "id": 9,
        "text": "It's 2027 you. That password you swore you'd remember? Gone. The reset email is your oldest friend now.",
        "scores": {"surprise": 1, "specificity": 1, "relatability": 2, "punch": 1},
    },
    {
        "id": 10,
        "text": "It's 2032 you. The 'temporary' chair from the curb is now the good chair. Guests sit on it. Respect it.",
        "scores": {"surprise": 2, "specificity": 2, "relatability": 1, "punch": 0},
    },
]

JUDGE_NOTES = {
    1: "Perfect 7/7: the most specific object (jeans bought 'for motivation'), the biggest time jump (ten years), and a surrender everyone recognises.",
    2: "Strong 6/7: the auto-renewing gym membership is painfully relatable, but the punch lands a beat late.",
    6: "Strong 6/7: the sourdough starter as family is surprising and specific, but slightly less universal.",
}


def total(candidate):
    return sum(candidate["scores"].values())


def play(a, b):
    if total(a) != total(b):
        return a if total(a) > total(b) else b
    return a if a["id"] < b["id"] else b


def run_tournament(candidates):
    games = []
    wins = {c["id"]: 0 for c in candidates}
    n = 0
    for i in range(len(candidates)):
        for j in range(i + 1, len(candidates)):
            n += 1
            winner = play(candidates[i], candidates[j])
            wins[winner["id"]] += 1
            games.append(
                {
                    "game": n,
                    "a": candidates[i]["id"],
                    "b": candidates[j]["id"],
                    "winner": winner["id"],
                    "score_a": total(candidates[i]),
                    "score_b": total(candidates[j]),
                }
            )
    standings = sorted(
        candidates, key=lambda c: (-wins[c["id"]], -total(c), c["id"])
    )
    return games, wins, standings


def verify(candidates, games, wins, standings):
    assert len({c["text"] for c in candidates}) == len(candidates), "duplicate lines"
    assert len(games) == 45, "round-robin must play 45 games"
    assert sum(wins.values()) == 45, "wins must sum to games"
    winner = standings[0]
    assert len(winner["text"]) <= 200, "entry over 200 chars"
    assert wins[winner["id"]] >= wins[standings[1]["id"]], "winner must lead"
    return winner


def main():
    games, wins, standings = run_tournament(CANDIDATES)
    winner = verify(CANDIDATES, games, wins, standings)
    runner_up = standings[1]
    print("TEXTS FROM YOUR FUTURE SELF — round-robin tournament")
    for c in standings:
        print(f"#{c['id']:>2} {wins[c['id']]}W {total(c)}/7  {c['text']}")
    print(f"WINNER: #{winner['id']} — {winner['text']}")
    print(
        f"MARGIN: {wins[winner['id']] - wins[runner_up['id']]} game(s) over #{runner_up['id']}"
    )
    print(f"JUDGE: {JUDGE_NOTES.get(winner['id'], '')}")
    print("ENTRY: " + winner["text"])
    print("--- games (jsonl) ---")
    for g in games:
        print(json.dumps(g, sort_keys=True))
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w") as f:
        f.write(winner["text"] + "\n")


if __name__ == "__main__":
    main()
