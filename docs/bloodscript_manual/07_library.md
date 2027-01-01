# What Is There to Use

You can write most of these in two ways: `text.trim()` or `trim(text)`. This page has the ones you need most.

## Texts

| Word | Gives |
|---|---|
| `len`, `upper`, `lower`, `trim`, `reverse` | the length in letters, or a new text |
| `split(",")`, `lines()`, `chars()` | a list |
| `replace(a, b)`, `repeat(n)`, `pad_left(n)`, `pad_right(n)` | a new text |
| `find(x)`, `contains(x)`, `starts_with(x)`, `ends_with(x)` | the place (-1: not there), or yes or no |
| `parse_int()`, `parse_float()` | a number, or an error |

## Lists

| Word | Gives |
|---|---|
| `push`, `pop`, `insert(i, x)`, `remove(i)` | change the list itself |
| `map`, `filter`, `reduce`, `any`, `all`, `count`, `find` | go through all with your function |
| `sort`, `sort_desc`, `sort_by_key`, `reverse`, `unique` | a new list |
| `sum`, `min`, `max`, `first`, `last` | one value |
| `take(n)`, `skip(n)`, `chunks(n)`, `zip(other)`, `group_by` | parts, pairs or groups |
| `join(", ")` | one text, of a list of texts |

## Maps

`keys`, `values`, `entries`, `has(name)`, `get(name, otherwise)`, `remove(name)`, `merge(other)` and `map_values`.

## Numbers

`abs`, `round`, `floor`, `ceil`, `min`, `max`, `clamp(x, low, high)`, `sqrt`, `pow`, and `format(x, 2)` for two digits behind the point.

## JSON

```bs
let order = json_parse(`{"total": 80, "lines": [30, 50]}`)
print(order.lines.sum())
print(json_stringify(#{ ok: true, total: order.total }))
```

```out
80
{"ok":true,"total":80}
```

## Search patterns

```bs
let line = "2027-01-01 WARN disk=91%"
print(line.regex_match("WARN|ERROR"))
print(line.regex_find("disk=(\\d+)").groups[0])
print("a  b   c".regex_replace("\\s+", " "))
```

```out
true
91
a b c
```

In a text a backslash is written twice. There is no pattern that takes for ever: the work is counted, as all other work.

## Dates

A time is a number of seconds since 1 January 1970, in UTC.

```bs
let t = parse_time("2027-01-01", "%F")
print(format_time(t, "%A %d %B %Y"))
print(format_time(t + 7 * 86400, "%F"))
print(time_parts(t).weekday)
```

```out
Friday 01 January 2027
2027-01-08
4
```

`weekday` begins with 0 for Monday.

## Only for the command

**These are not there inside an app**, unless that app gives them.

| Word | Does |
|---|---|
| `print`, `eprint`, `input("question: ")` | write and ask |
| `args()`, `env("HOME")`, `exit(1)` | the words behind the file, a variable of the system, stop |
| `read_file`, `write_file`, `append_file`, `remove_file`, `rename` | files |
| `list_dir`, `make_dir`, `exists`, `is_dir`, `is_file`, `cwd` | folders |
| `run("git", ["status"])` | starts a program. It gives `stdout`, `stderr`, `code` and `ok` |
| `now()`, `sleep(ms)`, `random(n)`, `rand_float()` | time and chance |

**Give `run` the words in a list**, as in the table. `run("git status")` in one text goes through the shell, and then a strange name of a file can do something you did not want.

## More than one file

`import "./tools/tax" as tax` takes the file `tools/tax.bs`, beside the file that asks for it. What stands at the top of that file is then `tax.NAME`.
