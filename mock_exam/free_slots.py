#!/bin/python3

from dataclasses import dataclass, field
from datetime import datetime, time
import math
import os
import random
import re
import sys

#
# Complete the 'freeSlots' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts following parameters:
#  1. STRING_ARRAY meetings
#  2. INTEGER minLength
#


def num_to_hours_mins(total_minutes: int) -> tuple[int, int]:
    hours, minutes = divmod(total_minutes, 60)
    return (hours, minutes)
        

@dataclass(frozen=True, order=True)
class Meeting:
    time: tuple[int, int]

    @classmethod
    def from_raw(cls, raw: str) -> "Meeting":
        start_raw, end_raw = raw.split("-")
        start = max(datetime.strptime(start_raw, "%H:%M").time(), time(hour=9, minute=0))
        end = min(datetime.strptime(end_raw, "%H:%M").time(), time(hour=17, minute=0))

        return cls(time= (start.hour *60 + start.minute, end.hour *60 + end.minute))

    @classmethod
    def from_minutes(cls, start: int, end: int) -> "Meeting":
        return cls(
            time=(start, end),
        )

    @property
    def length(self) -> int:
        return self.time[1] - self.time[0]

    def conflict(self, other_meeting_start, other_meeting_end) -> bool:
        return self. <= other_meeting_start and self.end >= other_meeting_end


    def __str__(self) -> str:
        start_hrs, start_mins = num_to_hours_mins(self.time[0])
        end_hrs, end_mins = num_to_hours_mins(self.time[1])

        start_time = time(hour=start_hrs, minute=start_mins)
        end_time = time(hour=end_hrs, minute=end_mins)

        return f"{start_time.strftime("%H:%M")}-{end_time.strftime("%H:%M")}"


        
@dataclass
class Calendar:
    meetings: set[Meeting] = field(default_factory = lambda: set())


    def find_available_slots(self, min_slot_length: int) -> list[Meeting]:
        free: list[Meeting] = []
        sorted_meetings = sorted(self.meetings)
        for i in range(9*60, 17*60+1, minLength):
            if sorted_meetings[i] - m.time[0] > min_slot_length:
                free.append(self.build_meeting_slots_between_time(m.time[1], m.time[0], min_slot_length))
        return sorted(free)
        
        


            
        




    

def freeSlots(meetings, minLength):
    normalized_meetings = set(Meeting.from_raw(meeting) for meeting in meetings)
    cal = Calendar(meetings=normalized_meetings)
    free_slots = cal.find_available_slots(minLength)
    return [str(slot) for slot in free_slots]
        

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
