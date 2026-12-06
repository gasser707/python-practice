#!/bin/python3

import os
import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum

TIMESTAMP_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}")  # YYYY-MM-DDTHH:MM:SS


class LogLevel(StrEnum):
    ERROR = "ERROR"
    WARN = "WARN"
    INFO = "INFO"


@dataclass(frozen=True)
class LogEntry:
    timestamp: datetime
    level: LogLevel
    service: str
    message: str


def summarizeErrors(logs: list[str]) -> list[str]:
    log_entries = [entry for line in logs if (entry := format_log(line)) is not None]
    error_logs = [entry for entry in log_entries if entry.level == LogLevel.ERROR]

    service_groups: defaultdict[str, list[LogEntry]] = defaultdict(list)
    for error_log in error_logs:
        service_groups[error_log.service].append(error_log)

    grouped_errs = []
    for service_name, service_errors in sorted(service_groups.items(), key=sort_log_group):
        # Stable sort: on equal timestamps the later log line stays last.
        latest = sorted(service_errors, key=lambda entry: entry.timestamp)[-1]
        grouped_errs.append(f"{service_name} {len(service_errors)} {latest.message}")
    return grouped_errs


def sort_log_group(item: tuple[str, list[LogEntry]]) -> tuple[int, str]:
    service_name, service_errors = item
    return (-len(service_errors), service_name)


def format_log(line: str) -> LogEntry | None:
    fields = line.strip().split(maxsplit=3)
    if len(fields) != 4:
        return None
    raw_timestamp, raw_level, service, message = fields

    timestamp = parse_iso_datetime(raw_timestamp)
    log_level = parse_log_level(raw_level)
    if timestamp is None or log_level is None:
        return None
    return LogEntry(timestamp, log_level, service, message)


def parse_iso_datetime(date_string: str) -> datetime | None:
    if not TIMESTAMP_PATTERN.fullmatch(date_string):
        return None
    try:
        return datetime.fromisoformat(date_string)  # also rejects impossible dates like 2026-02-30
    except ValueError:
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
