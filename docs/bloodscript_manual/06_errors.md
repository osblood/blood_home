# When Something Is Wrong

**An error says where it is, and often what you meant.** Many are found before the first line runs, such as a name that does not exist. `bloodscript --check FILE.bs` looks for those only.

## Go on after an error

```bs
let text = "12x"
let n = try { text.parse_int() } catch (e) { 0 }
print(n)
let why = try { 1 / 0 } catch (e) { "line ${e.line}: ${e.message}" }
print(why)
```

```out
0
line 4: division by zero
```

`e` has the message, the line and the column.

## Make an error yourself

`throw` takes any value, and `catch` gets that same value.

```bs
fn check(order) {
    if order.total < 0 { throw #{ code: 7, text: "less than nothing" } }
    order.total
}
print(try { check(#{ total: -5 }) } catch (e) { e.text })
```

```out
less than nothing
```

## What cannot be caught

**When the steps or the memory are used up, the script stops.** `try` does not help against that. Otherwise a script could go on for ever.

```sh
bloodscript --max-steps 1000 -e 'try { while true {} } catch (e) { print("caught") }' 2>&1 | grep -o "step limit exceeded"
```

```out
step limit exceeded
```

## Messages you will see

| What it says | What to do |
|---|---|
| `division by zero` | look first whether it is 0 |
| `integer overflow` | the number grew too large. Use one with a point: `1.0 * n` |
| `variable 'x' is used before it is set` | a function reads `x` before its line with `let` ran |
| `step limit exceeded` | a loop that does not end, or too much work for the limit |
| `module 'x' not found` | the file is looked for beside the file that asks for it |
| `did you mean '...'?` | a typing mistake, most of the time |
