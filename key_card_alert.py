#!/bin/python3

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
import math
import os
import random
import re
import sys

#
# Complete the 'alertNames' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts following parameters:
#  1. STRING_ARRAY names
#  2. STRING_ARRAY times
#


@dataclass(frozen=True)
class Swipe:
    swipe_time: datetime
    employee: str


def alertNames(names, times):
    # both arr as same size
    swipes = [
        swipe
        for i in range(len(names))
        if (swipe := build_swipe(name=names[i], time=times[i]))
    ]
    swipes_grouped_by_employee: defaultdict[str, list[Swipe]] = defaultdict(list)
    for s in swipes:
        swipes_grouped_by_employee[s.employee].append(s)
    naughty_list = [
        employee
        for employee, swipes in swipes_grouped_by_employee.items()
        if not all_swipes_allowed(swipes)
    ]
    return sorted(naughty_list)


def build_swipe(name: str, time: str) -> Swipe | None:
    parsed_time = parse_time(time)
    if parsed_time is not None:
        return Swipe(swipe_time=parsed_time, employee=name)
    return None


def parse_time(time: str) -> datetime | None:
    try:
        return datetime.strptime(time, "%H:%M")
    except (ValueError, TypeError):
        return None


def all_swipes_allowed(swipes: list[Swipe]) -> bool:
    if len(swipes)<3:
        return True
    window_start_idx = 0
    window_end_idx = 2
    sorted_swipes = sorted(swipes, key= lambda s: s.swipe_time)
    for i in range(len(sorted_swipes) - 2):
        if sorted_swipes[i + window_end_idx].swipe_time - sorted_swipes[i+ window_start_idx].swipe_time <= timedelta(hours=1):
            return False
    return True


if __name__ == "__main__":
    fptr = open(os.environ["OUTPUT_PATH"], "w")

    names_count = int(input().strip())

    names = []

    for _ in range(names_count):
        names_item = input()
        names.append(names_item)

    times_count = int(input().strip())

    times = []

    for _ in range(times_count):
        times_item = input()
        times.append(times_item)

    result = alertNames(names, times)

    fptr.write("\n".join(result))
    fptr.write("\n")

    fptr.close()
