#!/bin/python3

import os
from dataclasses import dataclass


def to_minutes(hh_mm: str) -> int:
    """'09:30' -> 570"""
    hours, minutes = hh_mm.split(":")
    return int(hours) * 60 + int(minutes)


def format_minutes(total_minutes: int) -> str:
    """570 -> '09:30'"""
    hours, minutes = divmod(total_minutes, 60)
    return f"{hours:02d}:{minutes:02d}"


@dataclass(frozen=True, order=True)
class TimeRange:
    start: int  # minutes since midnight
    end: int

    @classmethod
    def parse(cls, text: str) -> "TimeRange":
        """'09:30-10:00' -> TimeRange(start=570, end=600)"""
        start, end = text.split("-")
        return cls(start=to_minutes(start), end=to_minutes(end))

    @property
    def length(self) -> int:
        return self.end - self.start

    def clip_to(self, bounds: "TimeRange") -> "TimeRange":
        """The part of this range inside bounds. Length <= 0 if there's no overlap."""
        return TimeRange(start=max(self.start, bounds.start), end=min(self.end, bounds.end))

    def __str__(self) -> str:
        return f"{format_minutes(self.start)}-{format_minutes(self.end)}"


WORKDAY = TimeRange.parse("09:00-17:00")


@dataclass
class Calendar:
    workday: TimeRange
    meetings: list[TimeRange]

    def free_slots(self, min_length: int) -> list[TimeRange]:
        clipped = (meeting.clip_to(self.workday) for meeting in self.meetings)
        busy = sorted(meeting for meeting in clipped if meeting.length > 0)

        slots: list[TimeRange] = []
        free_from = self.workday.start
        for meeting in busy:
            if meeting.start > free_from:
                slots.append(TimeRange(start=free_from, end=meeting.start))
            free_from = max(free_from, meeting.end)
        if free_from < self.workday.end:
            slots.append(TimeRange(start=free_from, end=self.workday.end))

        return [slot for slot in slots if slot.length >= min_length]


def freeSlots(meetings: list[str], minLength: int) -> list[str]:
    calendar = Calendar(workday=WORKDAY, meetings=[TimeRange.parse(line) for line in meetings])
    return [str(slot) for slot in calendar.free_slots(minLength)]


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    meetings_count = int(input().strip())

    meetings = []

    for _ in range(meetings_count):
        meetings_item = input()
        meetings.append(meetings_item)

    minLength = int(input().strip())

    result = freeSlots(meetings, minLength)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
