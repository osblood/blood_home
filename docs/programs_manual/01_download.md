# Download a Program

Every program of Hero is ready to download, those in Rust and those in Blood. You need `curl` and `zstd`, and no account.

```bash
curl -fsSL https://herobuilds.gent02.grid.tf/packed/blood_code/blood_planner/development/intel/hplanner \
  | zstd -d -o hplanner && chmod +x hplanner
```

The address says what you get:

```text
/packed/<owner>/<repo>/<branch>/<computer>/<program>
```

| Part | What to fill in |
|---|---|
| owner | `lhumina_code` for Rust, `blood_code` for Blood |
| branch | the level: `development` is the newest, `integration` is tested together, `main` is released |
| computer | `intel` or `arm`, both Linux. Blood programs are there for `intel` only |

## Which programs are there

Leave out the last part:

```bash
curl https://herobuilds.gent02.grid.tf/packed/lhumina_code/hero_router/development/intel
```

## Good to know

- You get the last build that worked. A push that does not build never takes a program away.
- `?head=true` waits for a build of the newest commit. `?commit=<40 characters>` gives exactly that commit.
- `?hash=true` answers only the hash, to see if yours is still the newest.
- A program in Blood runs on Ubuntu and Debian, not on Alpine.
- With `lab` on your computer you do not need this: `lab service <name> --download --restart`.
