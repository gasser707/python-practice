#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'maxStalls' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY prices
#  2. LONG_INTEGER budget
#

def maxStalls(prices, budget):
    # 1) start at the first stall making a sliding window
    # 2) keep adding adjascent prices to the window
    # 3) stop when exceeding budget 
    max_num_stalls = 0
    for stall_window_start_idx in range(len(prices)):
        for stall_window_end_idx in range(len(prices)+1):
            current_total = sum(prices[stall_window_start_idx:stall_window_end_idx])
            current_num_stalls = stall_window_end_idx - stall_window_start_idx
            if current_total > budget:
                break
            max_num_stalls = max(max_num_stalls, current_num_stalls)
    return max_num_stalls
            


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    prices_count = int(input().strip())

    prices = []

    for _ in range(prices_count):
        prices_item = int(input().strip())
        prices.append(prices_item)

    budget = int(input().strip())

    result = maxStalls(prices, budget)

    fptr.write(str(result) + '\n')

    fptr.close()
