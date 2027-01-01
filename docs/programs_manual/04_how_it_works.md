# How It Works

```mermaid
flowchart LR
  You -->|push| Forge
  Forge -->|new commit| M[Build master]
  M -->|build and test| L[4 builders with Linux]
  M -->|build| A[1 Mac]
  L -->|app| M
  A -->|app| M
  M -->|files| P[Proxy]
  P -->|curl or drive| You
```

- **The build master** (`hbuildmaster`) decides what is built and where, and knows which build each branch serves. It is written in Blood itself.
- **The builders** (`hbuilder`) make it. Each build is of one commit.
- **The store** keeps the files on more than one machine. A file that is lost at the master comes back from there.
- **The proxy** (`hproxy`) is the door to the outside. It asks the build master for files over the binary protocol, and shows them as web addresses and as a drive.

A build stays for a week. Older ones go away, except those that a branch serves, those of its newest commit, the last two good and the last two bad ones of each branch, and those that somebody asked to keep. The same commit can be built again, but then with the newest libraries.

The apps in Rust are still built by an older farm, `hero_build_master`, with its own addresses.

## More to read

| For | Book |
|---|---|
| every option, what is watched, and your own build master | *Blood Buildmaster Manual* |
| the machines that build | *Blood Builder Manual* |
| doors and addresses | *Blood Proxy Manual* |
| the older farm, for Rust | *Hero Build Master Manual* |
