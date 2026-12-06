#!/bin/python3

from collections import defaultdict
from datetime import datetime
import math
import os
import random
import re
import sys
from enum import StrEnum

#
# Complete the 'summarizeErrors' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY logs as parameter.
#




class LogLevel(StrEnum):
    ERROR = "ERROR"
    WARN = "WARN"
    INFO = "INFO"



def summarizeErrors(logs):
    splitted_logs = [log.strip().split(" ", 3) for log in logs]
    all_fields_present  = [log for log in splitted_logs if len(log) == 4]
    structured_logs  = [{'timestamp': timestamp, 'level': level, 'service': service, 'message': message}  for timestamp, level, service, message in all_fields_present]
    cleaned_up_logs = [
        clean_log
        for log in structured_logs
        if (clean_log := format_log(log)) is not None
    ]
    error_logs = [log for log in cleaned_up_logs if log["level"] == LogLevel.ERROR]

    service_groups = defaultdict(list)
    for err_log in error_logs:
        service_groups[err_log["service"]].append(err_log)

    sorted_groups = dict(sorted(service_groups.items(), key= lambda item: sort_log_group(item) ))
    
    grouped_errs = []
    for service_name, error_logs in sorted_groups.items():
        error_logs.sort(key= lambda l: l["timestamp"])
        grouped_errs.append(
            f"{service_name} {len(error_logs)} {error_logs[-1]['message']}"
        )
    return grouped_errs



def sort_log_group(item: dict):
    service_name, logs = item
    return (-len(logs), service_name)

def format_log(log):
    timestamp = parse_iso_datetime(log['timestamp'])
    log_level = parse_log_level(log['level'])
    if timestamp and log_level:
        log['timestamp'] = timestamp
        log['level'] = log_level
        return log
    



def parse_iso_datetime(date_string: str) -> datetime | None:
    try:
        return datetime.fromisoformat(date_string)
    except (ValueError, TypeError):
        return None


def parse_log_level(log_level: str) -> LogLevel | None:
    try:
        return LogLevel(log_level.upper())
    except ValueError:
        return None

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    logs_count = int(input().strip())

    logs = []

    for _ in range(logs_count):
        logs_item = input()
        logs.append(logs_item)

    result = summarizeErrors(logs)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
