#!/bin/python3

from collections import defaultdict
from dataclasses import dataclass
import math
import os
import random
import re
import sys

#
# Complete the 'invalidTransactions' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY transactions as parameter.
#

@dataclass(order=True, frozen=True)
class Transaction:
    id: int
    time: int
    name: str
    amount: int
    city: str
    raw: str


def invalidTransactions(transactions):
    txns: list[Transaction] = [build_transaction(line, index) for index, line in  enumerate(transactions)] 
    invalid = sorted(invalid_txns(txns), key= lambda t: t.id)
    return [t.raw for t in invalid]
    

def invalid_txns(txns: list[Transaction]) -> list[Transaction]:
    invalid: set[Transaction] = set()
    txns_by_person: defaultdict[str, list[Transaction]] = defaultdict(list)
    for t in txns:
        if not valid_price(t):
            invalid.add(t)
        txns_by_person[t.name].append(t)

    for p_txns in txns_by_person.values():
        for i in range(len(p_txns)-1):
            for j in range(i+1,len(p_txns)):
                if different_city_less_with_less_than_hour(txn1=p_txns[j], txn2=p_txns[i]):
                    invalid.add(p_txns[j])
                    invalid.add(p_txns[i])
    return list(invalid)


def valid_price(txn: Transaction) -> bool:
    return txn.amount <= 1000

def different_city_less_with_less_than_hour(txn1: Transaction, txn2: Transaction) -> bool:
    return abs(txn1.time - txn2.time) <= 60 and txn1.city != txn2.city



def build_transaction(line: str, id: int) -> Transaction:
    name, time, amount, city = line.split(",", maxsplit=3)
    return Transaction(name=name, time=int(time), amount=int(amount), city=city, id=id, raw=line)
   

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    transactions_count = int(input().strip())

    transactions = []

    for _ in range(transactions_count):
        transactions_item = input()
        transactions.append(transactions_item)

    result = invalidTransactions(transactions)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
