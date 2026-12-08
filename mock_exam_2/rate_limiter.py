#!/bin/python3

import os
from collections import defaultdict, deque
from dataclasses import dataclass, field
from enum import StrEnum

#
# Complete the 'processRequests' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts following parameters:
#  1. STRING_ARRAY requests
#  2. INTEGER limit
#  3. INTEGER window
#


@dataclass(frozen=True)
class Request:
    user: str
    timestamp: int  # seconds

    @classmethod
    def parse(cls, raw: str) -> "Request":
        timestamp, user = raw.split()
        return cls(user=user, timestamp=int(timestamp))


class RequestVerdict(StrEnum):
    ALLOW = "ALLOW"
    DENY = "DENY"


@dataclass
class RateLimiter:
    limit: int
    window: int
    # user -> timestamps of their ALLOWED requests still inside the window, oldest first
    recent_allowed: defaultdict[str, deque[int]] = field(default_factory=lambda: defaultdict(deque))

    def check(self, request: Request) -> RequestVerdict:
        recent = self.recent_allowed[request.user]
        window_start = request.timestamp - self.window  # excluded: the window is (start, timestamp]

        while recent and recent[0] <= window_start:
            recent.popleft()

        if len(recent) >= self.limit:
            return RequestVerdict.DENY
        recent.append(request.timestamp)
        return RequestVerdict.ALLOW


def processRequests(requests: list[str], limit: int, window: int) -> list[str]:
    limiter = RateLimiter(limit=limit, window=window)
    return [limiter.check(Request.parse(raw)) for raw in requests]


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    requests_count = int(input().strip())

    requests = []

    for _ in range(requests_count):
        requests_item = input()
        requests.append(requests_item)

    limit = int(input().strip())

    window = int(input().strip())

    result = processRequests(requests, limit, window)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
