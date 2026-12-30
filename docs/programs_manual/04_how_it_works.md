# How It Works

```mermaid
flowchart LR
  You -->|push| Forge
  Forge -->|new commit| M[Build master]
  M -->|one build| B[15 builders]
  B -->|program| S[Shared store, 3 copies]
  S --> M
  M -->|files| P[Proxy]
  P -->|curl or drive| You
```

- **The build master** decides what is built and where, and knows which build each branch serves.
- **The builders** make it, Rust and Blood in the same way. Each build is of one commit.
- **The store** keeps every file three times, on different machines. A file that was asked for before comes from a cache.
- **The proxy** is the door to the outside. It asks the build master for files over the binary protocol, and shows them as web addresses and as a drive.

Builds older than a week go away, except the one that a branch serves and the releases. They can always be made again.

## More to read

| For | Book |
|---|---|
| every option of a download, and the interface for programs | *Hero Build Master Manual* |
| how Rust is built, tested and released | *Building Hero* |
| who runs the machines, and repairs | *Hero Build Farm: Operations* |
| doors and addresses | *Hero Proxy Manual* |
