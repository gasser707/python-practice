#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'processRequests' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts following parameters:
#  1. STRING_ARRAY requests
#  2. INTEGER limit
#  3. INTEGER window
#

def processRequests(requests, limit, window):
    # Write your code here
    pass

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
