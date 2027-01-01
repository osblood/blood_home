# In Your Own App

**This page is for who writes apps in Blood.** The library is `bloodscript`. It asks for no rights at all: `caps: []`.

Today you need its source for this, and Blood 0.0.25. See [How far it is](01_introduction.md).

## The idea

1. Make an engine.
2. Give it the functions that a script may use.
3. Compile the script once. Mistakes come out here.
4. Run it as often as you want, each time with your own data.

```blood
namespace shop

struct Shop { asked: u64 }

// What a script may use. It reads what came in, and sets the answer.
fn stock(mut s: Shop, mut call: bloodscript.Call) {
    if call.text(0) is .Some(_) {
        s.asked += 1
        call.ret = .Int(12)
    }
}

test "a rule of the shop" {
    let engine = bloodscript.Engine.create<Shop>()
    engine.register("stock", 1, stock, "how many there are")
    let rule = engine.compile("fn price(n) { if stock(\"book\") > 10 { n * 90 / 100 } else { n } }")?
    let shop = Shop { asked: 0 }
    assert engine.call(rule, "price", [.Int(50)], mut shop)? is .Int(45)
    assert shop.asked == 1
}
```

## What you need most

| You want | Use |
|---|---|
| to run the whole script | `engine.run(script, mut data)` |
| to call one function of it | `engine.call(script, "price", [...], mut data)` |
| other limits for one time | `engine.run_with_limits(script, mut data, limits)` |
| to know what it cost | `engine.run_with_stats(script, mut data, limits)` gives steps and memory |
| a value that each script can read | `engine.set_const("TAX", .Int(21))` |
| functions that read files or call services | `engine.register_host`, and `engine.run_with_host` with a layer of `bloodscript.Host` |
| variables that stay between two scripts | `engine.create_scope()`, and `engine.eval_scope` |

## When a script is wrong

`compile` and `run` fail with a `bloodscript.ScriptError`. It has `msg`, `line` and `col`, and `display()` makes a text of it for the one who wrote the script. `limit_error` says that a limit was reached.

When your own function finds something wrong, it sets `call.err` to a text. The script gets that as an error, at the line where it called you.

## Good habits

- **Compile once, and keep it.** Compile again only when the text changes.
- **Give small functions with a clear name**, such as `stock(name)`, and never one that runs any command or any query.
- **Show the error to the one who wrote the rule**, with its line. They can repair it, and you cannot.
- **Write down which functions there are.** `engine.registered()` gives the list, with the texts you gave.
