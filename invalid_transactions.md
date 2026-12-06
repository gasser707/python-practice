# Invalid Transactions

A payments team wants to flag suspicious card transactions. Each transaction is a string:

```
<name>,<time>,<amount>,<city>
```

for example `"amy,20,800,paris"`. `time` is in minutes from the start of the day, and `amount` is a whole number.

A transaction is **invalid** if **either**:

1. its `amount` is greater than `1000`, **or**
2. the same person made **another** transaction in a **different city** within 60 minutes of it, before or after, with 60 itself included.

## Function Description

Complete the function `invalidTransactions` in the editor below.

`invalidTransactions` has the following parameter:

- `string transactions[n]`: the transactions, not necessarily in time order

**Returns**

- `string[]`: every invalid transaction, exactly as given, **in the same order as the input**. If the same transaction string appears twice and is invalid, include it twice. Return an empty list if all are valid.

## Rules

- Rule 2 compares the transaction against every *other* transaction by the same person. Both transactions in such a pair are invalid.
- Transactions in the **same** city are never a problem for rule 2, however close together.
- Different people never affect each other.
- A transaction that breaks both rules is listed once.

## Input Format

The first line contains an integer `n`. Each of the next `n` lines contains one transaction.

## Constraints

- `1 ≤ n ≤ 2000`
- `name` and `city` are 1 to 10 lowercase letters.
- `0 ≤ time ≤ 1000`, `0 ≤ amount ≤ 2000`
- Every line is well-formed: no validation needed.

## Sample Input 0

```
4
amy,20,800,paris
amy,50,100,berlin
bob,10,1200,rome
bob,500,50,rome
```

## Sample Output 0

```
amy,20,800,paris
amy,50,100,berlin
bob,10,1200,rome
```

## Explanation 0

- amy's two transactions are 30 minutes apart in different cities, so both are invalid.
- bob's first transaction is over 1000. His second is in the same city, and small, so it's valid.

## Sample Input 1

```
3
cara,0,10,oslo
cara,61,10,lima
cara,200,1001,oslo
```

## Sample Output 1

```
cara,200,1001,oslo
```

## Explanation 1

The first two are in different cities but 61 minutes apart, which is just outside the window. The third is over 1000.
