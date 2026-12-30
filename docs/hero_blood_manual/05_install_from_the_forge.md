# Install One Thing From the Forge

Chapter 4 installs everything. Often you want one repo, or one program. This chapter shows the remote ways.

## Get a repo

With `hlab`, which is what you have after chapter 4:

```bash
hlab repo list                 # the repos on this machine
hlab repo pull blood_planner   # clone it if missing, else fast-forward it
hlab repo status
```

The repo lands in `~/hero/code/<repo>`, on `development`. All work happens there. Do not make a second clone or a worktree for the same repo.

Without `hlab`, `git` does the same:

```bash
git clone --branch development https://forge.ourworld.tf/blood_code/blood_planner ~/hero/code/blood_planner
```

## Build and install one program

```bash
hlab install hplanner          # get it, build it, install it to ~/hero/bin, start it
hlab build hplanner --restart  # build what is in the checkout, install it, restart the service so it uses the new program
hlab service start hplanner    # start by the name of the program
```

Both take the program names of chapter 2 and the deployments of chapter 4. It compiles on this machine only. To get programs that are built already: `hlab service hplanner --download` (chapter 4).

## Build it by hand

```bash
cd ~/hero/code/blood_planner
make install                   # build every program of the repo and copy it to ~/hero/bin
hplanner --start               # register with hero_proc, start, and wait until it answers
```

`make install` puts **all** the programs of a repo in `~/hero/bin`.

## Blood itself from the Forge

The Blood toolchain is not in the Forge. It comes from its own installer, pinned by version and checked by SHA-256 (chapter 3). Our repos fetch it for you with `make setup`.

## Pull a newer version of everything

```bash
hlab update
```

It brings `hlab` itself up to date first. Then it fast-forwards the repo of every app that is installed, builds those with something new, and restarts their services when they run. Local commits are not lost: a repo that cannot fast-forward keeps its HEAD and says so.

## Share your work back

```bash
hlab repo commit blood_planner -m "what changed"
hlab repo push blood_planner
```

`push` commits everything in the checkout, so read `git status` first. Every push to `development` is built by the build farm.
