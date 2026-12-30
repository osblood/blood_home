# Working on It

## Get the code

```bash
lab repo pull blood_code/blood_oschema
```

It comes to `~/hero/code/blood_oschema`, on the branch `development`. All work happens there.

## Build and test

Blood is one program, `blood`. In a repo:

```bash
blood check      # does it compile
blood lint
blood test
```

- Every repo names the version of Blood it needs in `workspace.blood`. Move to a new version on purpose: versions break old code.
- `lab build` does not build Blood. The build farm does: see the book *Get and Build Programs*. Run the checks above before a push.

## Update a contract

```bash
rsync -a --delete ~/hero/code/hero_foundry/services/ ~/hero/code/blood_foundry/services/
```

Then commit the copy by itself, so that the change of the contract can be seen.

| Repo | Where its `services/` comes from |
|---|---|
| blood_oschema | `hero_proc/services/hero_proc` |
| blood_planner | `hero_planner/services/hero_planner`: `make contract` there |
| blood_business | `hero_business/services/hero_business`: `make contract` there |
| blood_foundry | `hero_foundry/services` |
| blood_office | `hero_office_ui/services` |
