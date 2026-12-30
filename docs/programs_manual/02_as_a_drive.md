# Look Around, or Open It as a Drive

The programs of public repos are also there as folders with files. Start at the top and follow the names:

```bash
curl https://herobuilds.gent02.grid.tf/files/
curl https://herobuilds.gent02.grid.tf/files/blood_code/blood_planner/development/
curl -fO https://herobuilds.gent02.grid.tf/files/blood_code/blood_planner/development/linux-x86_64/hplanner.zst
```

- In a browser the same address shows pages.
- As a network drive: connect to `https://herobuilds.gent02.grid.tf/files/` (WebDAV). In the Finder that is *Go, Connect to Server*. It is for reading only.
- A download that broke off goes on with `curl -C - -O <address>`.
- For a list that a program can read, add `-H 'accept: application/json'`.

## Which of the two

| | `/packed/...` | `/files/...` |
|---|---|---|
| Good for | scripts and installing | looking around, a drive |
| Newest commit, or one commit | yes, it can start the build | no, only what is ready |
| Name of the computer | `intel`, `arm` | in full: `linux-musl-x86_64`, `linux-x86_64` for Blood |
| Programs of a private repo, such as all of `lhumina_code` | for who knows the address | not shown |

The private ones as a drive: your own hero_router has them for you, when you may read the repo on the Forge.
