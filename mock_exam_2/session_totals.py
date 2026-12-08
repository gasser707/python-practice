#!/bin/python3

from collections import defaultdict
from dataclasses import dataclass
from enum import StrEnum
import math
import os
import random
import re
import sys

#
# Complete the 'sessionTotals' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY events as parameter.
#

MID_NIGHT = 24*60

def parse_hrs_mins(raw: str) -> tuple[int, int]:
    hrs, mins = raw.split(":")
    return (int(hrs), int(mins))

@dataclass(frozen=True)
class Session:
    start: int
    end: int

    @property
    def length(self) -> int:
        return self.end -self.start

class EventKind(StrEnum):
    LOGIN = "LOGIN"
    LOGOUT = "LOGOUT"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, order=True)
class ActivityEvent:
    time: int
    user: str
    kind: EventKind

    @classmethod
    def parse(cls, raw) -> "ActivityEvent":
        raw_time, name, event_kind = raw.split()
        hrs,mins = parse_hrs_mins(raw_time)
        return cls(user=name,time = hrs*60+mins, kind=EventKind(event_kind) )
            
def sessionTotals(events):
    # Write your code here
    sorted_events : list[ActivityEvent] = [ActivityEvent.parse(raw=e) for e in events]
    if not sorted_events:
        return []
    events_by_user: defaultdict[str, list[ActivityEvent]] = defaultdict(list)
    for e in sorted_events: 
        events_by_user[e.user].append(e)

    sessions_by_user: defaultdict[str, list[Session]] = defaultdict(list)

    for user, u_events in events_by_user.items():
        sessions_by_user[user].extend(build_user_sessions(events=u_events))

    user_session_sum = {user: sum(s.length for s in sessions) for user, sessions in sessions_by_user.items()}
    sorted_user_sessions_sum = dict(sorted(user_session_sum.items(), key=lambda item: (-item[1],item[0] )))
    return [f"{user} {total}" for user, total in sorted_user_sessions_sum.items()]
    


def build_user_sessions(events: list[ActivityEvent]) -> list[Session]:
    if not events:
        return []
    sessions: list[Session] = []

    # remove duplicate events, and login events followed by login and logout followed by logout
    last_event = ActivityEvent(user=events[0].user, time=0, kind=EventKind.UNKNOWN)
    for e in events:
        if (last_event.kind == EventKind.LOGIN and e.kind == EventKind.LOGIN) or(last_event.kind == EventKind.LOGOUT and e.kind == EventKind.LOGOUT) or (last_event.kind == EventKind.UNKNOWN and e.kind == EventKind.LOGOUT):
            continue
        if last_event.kind == EventKind.LOGIN and e.kind == EventKind.LOGOUT:
            sessions.append(Session(start=last_event.time, end=e.time))
        last_event = e
    
    if last_event.kind == EventKind.LOGIN:
        sessions.append(Session(start=last_event.time, end=MID_NIGHT))
    return sessions




if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    events_count = int(input().strip())

    events = []

    for _ in range(events_count):
        events_item = input()
        events.append(events_item)

    result = sessionTotals(events)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
