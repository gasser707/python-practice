# Warehouse Orders

A small warehouse processes customer orders against its stock. You get the starting stock and a list of orders, and must report which orders were rejected.

Stock lines look like `"apple 5"`: an item name and a quantity. **The same item can appear on several stock lines**, and the quantities add up.

Order lines look like `"A1 apple:4,pear:1"`: an order ID, a space, then one or more `item:quantity` pairs separated by commas.

Orders are processed **one at a time, in the given order**:

- An order is **fulfilled** only if there's enough stock for **every** item in it. The stock is then reduced.
- Otherwise the order is **rejected** as a whole, and the stock doesn't change at all. There are no partial shipments.
- An item can appear more than once in the same order (`"apple:3,apple:2"`). Its quantities add up.
- An item that isn't in stock counts as quantity 0.

## Function Description

Complete the function `rejectedOrders` in the editor below.

`rejectedOrders` has the following parameters:

- `string stock[n]`: the starting stock lines
- `string orders[m]`: the order lines, in processing order

**Returns**

- `string[]`: the IDs of rejected orders, in processing order. Return an empty list if every order is fulfilled.

## Input Format

The first line contains `n`. Each of the next `n` lines contains a stock line.
The next line contains `m`. Each of the next `m` lines contains an order line.

## Constraints

- `1 ≤ n ≤ 1000`, `1 ≤ m ≤ 10^4`
- Each order has 1 to 10 `item:quantity` pairs.
- Item names are 1 to 10 lowercase letters. Order IDs are unique letters and digits.
- All quantities are integers from 1 to 1000.
- Every line is well-formed.

## Sample Input 0

```
4
apple 5
pear 2
apple 3
milk 1
5
A1 apple:4,pear:1
A2 milk:2
A3 apple:3,apple:2
A4 pear:1,apple:4
A5 bread:1
```

## Sample Output 0

```
A2
A3
A5
```

## Explanation 0

Starting stock: apple 8, pear 2, milk 1.

- `A1` is fulfilled. Stock: apple 4, pear 1.
- `A2` needs 2 milk but there's only 1, so it's rejected.
- `A3` needs 3 + 2 = 5 apples but there are only 4, so it's rejected.
- `A4` is fulfilled. Stock: apple 0, pear 0.
- `A5` asks for bread, which isn't in stock, so it's rejected.

## Sample Input 1

```
2
tea 2
cup 1
2
B1 tea:1,cup:2
B2 tea:2
```

## Sample Output 1

```
B1
```

## Explanation 1

`B1` is short on cups, so it's rejected, and **its tea isn't taken either**. That leaves 2 tea for `B2`.
