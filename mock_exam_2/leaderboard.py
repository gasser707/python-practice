#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'rankPlayers' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY results as parameter.
#

def rankPlayers(results):
    # Write your code here
    pass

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
