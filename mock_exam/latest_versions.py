#!/bin/python3

from collections import defaultdict
from dataclasses import dataclass, field
import math
import os
import random
import re
import sys

#
# Complete the 'latestVersions' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY releases as parameter.
#

@dataclass(frozen=True)
class PackageRelease:
    name: str
    raw: str
    major_version: int = field(default=0)
    minor_version: int = field(default=0)
    patch_version: int = field(default=0)
    build_version: int = field(default=0)
    yanked: bool = field(default=False)


    def __lt__(self, other):
        return (
            self.major_version,
            self.minor_version,
            self.patch_version,
            self.build_version,
        ) < (
            other.major_version,
            other.minor_version,
            other.patch_version,
            other.build_version,
        )

    @classmethod
    def from_line(cls, line: str) -> "PackageRelease":
        details = line.split()
        yanked = False
        if details[-1] == 'yanked':
            yanked = True
                
        name, version = details[0], details[1]
        version_details = version.split(".")
        major = int(version_details[0])
        minor = int(version_details[1]) if len(version_details) > 1 else 0
        patch = int(version_details[2]) if len(version_details) > 2 else 0
        build = int(version_details[3]) if len(version_details) > 3 else 0
    
        return cls(name=name, yanked =yanked, raw= line, major_version = major, minor_version = minor, patch_version = patch, build_version= build)

        




def latestVersions(releases):
    releases = [PackageRelease.from_line(l) for l in releases]
    no_yanked = [r for r in releases if not r.yanked]
    releases_by_name: defaultdict[str, list[PackageRelease]] = defaultdict(list)
    for r in no_yanked:
        releases_by_name[r.name].append(r)

    latest_per_package = [max(r) for r in releases_by_name.values()]
    sort_by_name =  sorted(latest_per_package, key=lambda r: r.name)
    return [r.raw for r in sort_by_name]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    releases_count = int(input().strip())

    releases = []

    for _ in range(releases_count):
        releases_item = input()
        releases.append(releases_item)

    result = latestVersions(releases)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
