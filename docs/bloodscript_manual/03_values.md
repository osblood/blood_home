# Values

**There are numbers, texts, yes and no, lists, maps and functions. You do not say which kind a variable has.**

| Kind | You write |
|---|---|
| whole number | `42`, `-17`, `1_000_000` |
| number with a part behind the point | `1.5`, `1e-3` |
| yes or no | `true`, `false` |
| text | `"hello"` |
| list | `[1, 2, 3]` |
| map: names with values | `#{ name: "Ann", age: 30 }` |
| nothing | `()` |

`let` makes a variable, which you can change. `const` makes one that stays as it is.

## Numbers

```bs
print(7 / 2)
print(7.0 / 2)
print(7 % 2)
print(format(19.5, 2))
```

```out
3
3.5
1
19.50
```

**Two whole numbers give a whole number.** Write a point in one of them when you want the rest too. A number that grows too large is an error, and never a wrong answer.

## Texts

`$name` or `${...}` in a text puts a value there. For a real dollar sign write `$$`.

```bs
let name = "Zoé"
print("$name has ${name.len()} letters, and pays $$5")
print(name.upper())
print("a,b,c".split(","))
print("order 12".replace("12", "13"))
```

```out
Zoé has 3 letters, and pays $5
ZOÉ
["a", "b", "c"]
order 13
```

Text between backticks stays as it is: in `` `$name` `` nothing is filled in.

## Lists

The first one has number 0.

```bs
let days = ["mon", "tue"]
days.push("wed")
print(days[0], days.len())
print(days[1..3])
print("tue" in days)
```

```out
mon 3
["tue", "wed"]
true
```

**Write `days.push("wed")`, and not `days = days.push("wed")`.** `push` changes the list and gives nothing back, so the second line would leave you with nothing.

## Maps

```bs
let order = #{ total: 80, kind: "book" }
order.total += 5
order["day"] = "tue"
print(order)
print(order.get("coupon", "none"))
for key, value in order { print("$key: $value") }
```

```out
#{"day": "tue", "kind": "book", "total": 85}
none
day: tue
kind: book
total: 85
```

A map is always in order of its names. To read a name that is not there is an error, so use `get` with what you want in that case.

## A copy is a copy

`let b = a` makes a second list. What you do with `b` does not change `a`. The same goes for what you give to a function.

```bs
let a = [1, 2]
let b = a
b.push(3)
print(a, b)
```

```out
[1, 2] [1, 2, 3]
```
