# Get One Program, Keep It New

**You do not need all of it.** One service, with what it stands on, is enough to begin.

## One program

```bash
hlab service hplanner --download    # ready to run
hlab install hplanner               # or: get the code, build it, start it
```

## Its code

```bash
hlab repo pull blood_planner        # to ~/hero/code/blood_planner, or bring it up to date
cd ~/hero/code/blood_planner
make run                            # build, install, start
```

Without `hlab`, `git` does the same:

```bash
git clone https://forge.ourworld.tf/blood_code/blood_planner ~/hero/code/blood_planner
```

The repos lie beside each other in `~/hero/code`, because a build looks for `../blood_lib` and `../blood_oschema`.

## Up to date

```bash
hlab update
```

It brings `hlab` up to date first. Then it gets the newest code of every app that you installed, builds those with something new, and starts their services again when they ran. Your own commits are not lost: a repo that cannot simply go forward stays as it is, and `hlab` says so.

## Which programs are ready

```bash
curl https://herobuilds.gent02.grid.tf/packed/blood_code/blood_planner/development/intel
```

That lists the programs of one repo, each with its hash. More about it is in the book *Get and Build Programs*, in this same repo.
