# Build a Program in Blood

## On your computer

```bash
lab repo pull blood_code/blood_planner
cd ~/hero/code/blood_planner
make build
make test
make run
```

`workspace.blood` names the version of Blood that the repo needs, and `blood` takes that one.

## On the farm

Push your work, then ask for the build of the newest commit. The answer comes when it is done:

```bash
curl -fsSL "https://herobuilds.gent02.grid.tf/packed/blood_code/blood_planner/development/intel/hplanner?head=true" \
  | zstd -d -o hplanner
```

- A push in Rust starts its build by itself. **A push in Blood does not**: the first download after it does, or `?head=true`.
- When a build fails, the answer gives the build. Its log is on the [page of the build farm](https://herobuilds.gent02.grid.tf/local/hero_build_master/ui/).

## What the farm needs of a repo

- A `Makefile` with a target `release` or `build` that puts the program in `target/`.
- The libraries `blood_lib`, `blood_oschema` and `poraui` stand beside the repo; the farm brings them.
- The build runs in a container with Blood 0.0.26 and 0.0.28, Rust, the window libraries and OpenSSL.
