# Functions

```bs
fn with_tax(price, rate) { price * (100 + rate) / 100 }
print(with_tax(200, 21))
```

```out
242
```

The last value in a function is its answer. `return` gives one earlier.

## A function as a value

`{ x => x * 2 }` is a function without a name. Lists take such functions:

```bs
let prices = [12, 80, 45]
print(prices.map({ p => p * 2 }))
print(prices.filter({ p => p > 40 }))
print(prices.reduce(0, { sum, p => sum + p }))
print(prices.sort())
print(prices)
```

```out
[24, 160, 90]
[80, 45]
137
[12, 45, 80]
[12, 80, 45]
```

**These give a new list.** The old one stays as it was, as the last line shows.

You can put them behind each other, also on a next line:

```bs
let words = ["pear", "fig", "apple"]
print(words
    .filter({ w => w.len() > 3 })
    .map({ w => w.upper() })
    .join(" and "))
```

```out
PEAR and APPLE
```

## What a function sees

A function made with `fn` at the top of the file sees the variables at the top as they are **now**. A function without a name keeps what they were **when it was made**.

```bs
let count = 0
fn add() { count += 1 }
let before = { => count }
add()
add()
print(count, before())
```

```out
2 0
```
