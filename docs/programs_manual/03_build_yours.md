# Build an App in Blood

## On your computer

```bash
hlab repo pull blood_code/blood_planner
cd ~/hero/code/blood_planner
make build
make test
make run
```

`workspace.blood` names the version of Blood that the repo needs, and `blood` takes that one.

## On the build machines

**Push your work, and that is all.** The build master looks at the Forge every minute. Each new commit on `development`, `integration` or `main` of a repo in `blood_code` is built for Linux and for the Mac, and tested on Linux. A few minutes later the address of the app gives the new one.

Is your commit there already?

```bash
curl -fsS https://builds.twin.tf/latest/development/linux-x86_64/VERSIONS | grep hplanner
```

On the Hero where the build master runs:

```bash
hbuildmaster builds blood_code/blood_planner    # the newest builds, and how they went
hbuildmaster log fs01                           # the log of one
hbuildmaster build blood_code/blood_planner     # build it now
```

From another Hero that may use it, open its app: `hnav NAME:blood_buildmaster/builds`, where NAME is what your router calls that Hero.

- When only the tests fail, the app is there all the same: look at `hbuildmaster builds`.
- A change in `blood_lib` does not build the apps that use it. They take it with their own next commit.

## What is needed of a repo

- An `hlab.toml` that names the apps, and the standard `Makefile`. A repo without `hlab.toml` needs a `Makefile` with a target `release` or `build` that puts the app in `target/`.
- The libraries `blood_lib`, `blood_oschema` and `poraui` stand beside the repo; the builder brings them.
- On Linux the build runs in a container with Blood 0.0.28 and 0.0.29, Rust, the window libraries and OpenSSL. On the Mac it runs without a container. For a repo that needs OpenSSL there, hlab takes the one of Homebrew.
