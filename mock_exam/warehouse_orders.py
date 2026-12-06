#!/bin/python3

from collections import defaultdict
from dataclasses import dataclass, field
from enum import StrEnum
import math
import os
import random
import re
import sys

#
# Complete the 'rejectedOrders' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts following parameters:
#  1. STRING_ARRAY stock
#  2. STRING_ARRAY orders
#



@dataclass(frozen=True)
class OrderItem:
    name: str
    quantity: int

@dataclass(order=True)
class Order:
    id: int
    public_id: str
    items_qty: defaultdict[str, int] = field(default_factory= lambda: defaultdict(int))

    def add_item(self, order_item: OrderItem) -> None:
        if self.items_qty.get(order_item.name):
            self.items_qty[order_item.name] += order_item.quantity
        else:
         self.items_qty[order_item.name] = order_item.quantity


@dataclass(frozen=True)
class StockItem:
    name: str
    quantity: int

@dataclass
class Stock:
    items_qty: defaultdict[str, int] = field(default_factory= lambda: defaultdict(int))

    def add_item(self, stock_item: StockItem) -> None:
        if self.items_qty.get(stock_item.name):
            self.items_qty[stock_item.name] += stock_item.quantity
        else:
         self.items_qty[stock_item.name] = stock_item.quantity

    def can_process_order(self, order: Order) -> bool:
        for i, q in order.items_qty.items():
            if not self.items_qty[i]:
                return False
            if self.items_qty[i] - q < 0:
                return False
        return True

    def process_order(self, order: Order) -> None:
        for i,q in order.items_qty.items():
            self.items_qty[i] -= q
         


        


    
def rejectedOrders(stock, orders):
    stock_items = [parse_stock_line(l) for l in stock]
    stock = build_stock(stock_items=stock_items)
    orders = [parse_order_line(l,i ) for i, l in enumerate(orders)]

    rejected = []

    for o in orders:
        if stock.can_process_order(order=o):
            stock.process_order(order=o)
        else:
            rejected.append(o.public_id)
    return rejected

def parse_stock_line(line: str) -> StockItem:
    name, qty = line.split()
    return StockItem(name=name, quantity=int(qty))
    
def build_stock(stock_items: list[StockItem]) -> Stock:
    stock = Stock() 
    for i in stock_items:
        stock.add_item(i)
    return stock

def parse_order_line(line: str, id: int) ->  Order:
    public_id, details = line.split()
    items_raw = details.split(",")
    order_items: list[OrderItem] = []
    for i in items_raw:
        name, qty = i.split(":")
        order_items.append(OrderItem(name=name, quantity=int(qty)))

    order = Order(id= id, public_id=public_id)
    for i in order_items:
        order.add_item(i)
    return order


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    stock_count = int(input().strip())

    stock = []

    for _ in range(stock_count):
        stock_item = input()
        stock.append(stock_item)

    orders_count = int(input().strip())

    orders = []

    for _ in range(orders_count):
        orders_item = input()
        orders.append(orders_item)

    result = rejectedOrders(stock, orders)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
