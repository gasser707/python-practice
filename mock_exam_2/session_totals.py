#!/bin/python3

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

def sessionTotals(events):
    # Write your code here
    pass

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
