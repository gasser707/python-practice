#!/bin/python3

import os
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass

#
# Complete the 'rankPlayers' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY results as parameter.
#


@dataclass(frozen=True)
class GameResult:
    player: str
    points: int

    @classmethod
    def parse(cls, raw: str) -> "GameResult":
        player, points = raw.split()
        return cls(player=player, points=int(points))


def rankPlayers(results: list[str]) -> list[str]:
    totals = total_points_by_player(GameResult.parse(line) for line in results)
    standings = sorted(totals.items(), key=lambda item: (-item[1], item[0]))  # score desc, then name
    return [f"{rank} {player} {score}" for rank, player, score in assign_ranks(standings)]


def total_points_by_player(results: Iterable[GameResult]) -> dict[str, int]:
    totals: defaultdict[str, int] = defaultdict(int)
    for result in results:
        totals[result.player] += result.points
    return totals


def assign_ranks(standings: list[tuple[str, int]]) -> list[tuple[int, str, int]]:
    """Ties share a rank, and the next score skips past them: 1, 2, 2, 2, 5."""
    ranked: list[tuple[int, str, int]] = []
    rank = 0
    tied_with_previous = 0
    previous_score: int | None = None

    for player, score in standings:
        if score != previous_score:
            rank += 1 + tied_with_previous
            tied_with_previous = 0
        else:
            tied_with_previous += 1
        ranked.append((rank, player, score))
        previous_score = score

    return ranked


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    results_count = int(input().strip())

    results = []

    for _ in range(results_count):
        results_item = input()
        results.append(results_item)

    result = rankPlayers(results)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
