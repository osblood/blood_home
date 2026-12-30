# Connect Two Heroes

**With one link, `hnav` on your computer works with the services of another Hero, as a full admin.** No port has to be opened: the two Heroes find each other over [Mycelium](https://github.com/threefoldtech/mycelium), a network that encrypts from end to end.

## Connect, in two steps

**On the Hero that lets you in:**

```bash
hnav connect init
```

It prints a link, and the same as a key and a secret. The link works once, for an hour.

**On your computer**, one of these:

```bash
hnav connect 'hero://pair/v1/a9ed…4316/7K2QH-…?name=berlin'     # the link
hnav connect a9ed…4316 7K2QH-…                                  # the key and the secret
hnav connect a9ed…4316                                          # it asks for the secret
```

Then open the Navigator with that Hero:

```bash
hnav --hero berlin
```

*Marketplace* now lists the happs of berlin, and each one that you open talks to berlin.

> **Careful.** Who has the link is a full admin of that Hero. Give it only to somebody you trust, and not in a public chat. With the key alone nobody gets in.

## With buttons

Open *Heroes* in the Navigator.

| You want to | Do this |
|---|---|
| join another Hero | paste the link under *Join another Hero*, and press *Join* |
| let somebody in here | press *Make a link*, then *Copy link* |
| work with another Hero | press *Use* on its card. `hnav` remembers it for the next time |
| go back to your own | press *Use local* |

On Linux, `hnav connect links` makes a click on such a link open this page, with the link filled in. Nothing happens before you press *Join*.

## Which Hero am I on?

It is on top of every window: **This Hero (local)**, or **Hero berlin**. The title of a happ's window says it too.

- `local` is always the Hero of your own account.
- `hnav --hero NAME` and `hnav NAME:SERVICE/HAPP` choose another one. Without them a happ, or a folder with flows, that you open from the command line is on `local`.
- With `--hero`, the flows of a folder run on that Hero too.
- *Files*, *Books*, *System* and *Ask AI* are always about your own computer, and the bar says so.

```bash
hnav berlin:hero_proc/proc        # one happ of berlin, at once
hnav connect list                 # the Heroes you know, and what you may do there
```

## Say who you are

The other side sees your key, and that says little. So tell your Hero who it is. It passes this on to each Hero that it connects to, and gets the same from them:

```bash
hnav connect me "Laptop of Ada" --person "Ada" --contact "ada@example.com" --place "Brussels"
hnav connect me                   # what is there now
```

These are your own words; only the key is proven. The other side sees them in its list of Heroes and, in the console of hero_router, with your key. For one time only: `hnav connect LINK --as "Ada, from the train"`.

## More choices

| Option | Of | What it does |
|---|---|---|
| `--for 7d` | `init` | how long the link works: a minute (`1m`) to `30d` |
| `--uses 5` | `init` | how many can use it |
| `--name berlin` | `init` | what the others will call this Hero |
| `--name berlin` | `connect LINK` | what you call it. Small letters, digits, `-`, `_` and `.` |

## Take it back

- **You leave:** `hnav connect forget berlin` takes it off your list. What berlin may do on your Hero goes with it.
- **You want somebody out:** in the console of hero_router, under *Access*, *Keys*, remove the access of that key. A link that was not used yet is closed under *Invites*.

## When it does not work

| It says | Do this |
|---|---|
| `pairing refused` | the link was used, or is too old. Ask for a new one |
| `no Hero is called …` | `hnav connect list` shows the names you have |
| `does not answer` | is that computer on, and does its hero_router run? |
| *No rights* or *Some rights* | you know that Hero, but are no admin there. Ask for a link |
