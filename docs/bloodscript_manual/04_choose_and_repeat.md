# Choose and Repeat

## If

```bs
let total = 80
let price = if total > 50 { total * 90 / 100 } else { total }
print(price)
```

```out
72
```

`if` gives a value, so you can put it behind `let`. Between the words use `&&` for and, `||` for or, and `!` for not. The condition must be `true` or `false`: a number or a text is an error there.

## Match

For more than two cases:

```bs
fn size(n) {
    match n {
        0 => "nothing"
        1 | 2 => "a few"
        3..=10 => "some"
        x if x < 0 => "less than nothing"
        _ => "many"
    }
}
print(size(0), size(2), size(7), size(-1), size(99))
```

```out
nothing a few some less than nothing many
```

The first line that fits is taken. `_` fits always. When nothing fits, it is an error.

## Repeat

```bs
for i in 1..4 { print(i) }
for day in ["mon", "tue"] { print(day) }
let n = 1
while n < 100 { n *= 3 }
print(n)
```

```out
1
2
3
mon
tue
243
```

`1..4` stops before 4. `1..=4` takes the 4 along. With `for i, x in list` you get the place and the value, and with `for name, value in map` the name and the value.

`break` stops a loop, and `continue` goes on with the next round. Give a loop a name to stop it from within another one:

```bs
search: for i in 1..20 {
    for j in 1..20 {
        if i * j == 91 { print(i, j); break search }
    }
}
```

```out
7 13
```
