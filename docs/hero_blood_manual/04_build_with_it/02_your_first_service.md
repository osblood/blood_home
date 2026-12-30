# Your First Service

**A script makes a small service that works. Then you change it.** It keeps notes: one stored type, one method of its own, and all the standard commands. With Blood installed, it takes a few minutes.

You need the repos `blood_lib`, `blood_oschema` and `blood_skills` in `~/hero/code`, and `hero_proc` and `hero_router` running. The [install script](../02_use_it/01_install.md) brings the first two; `hlab repo pull blood_code/blood_skills` the third.

## Make it

```bash
export PATH=$HOME/.local/blood:$PATH
~/hero/code/blood_skills/skills/blood_service/scripts/new_service.sh \
    ~/hero/code/blood_notes blood_notes notes
cd ~/hero/code/blood_notes
```

> **Careful.** On 30 December 2026 the script stops at its last step with *authority approval required*: the store now also wants random numbers, and the template does not grant that yet. Say yes to it yourself, and go on:
>
> `perl -pi -e 's/\[\.Clock, \.Fs, \.Stdio\]/[.Clock, .Fs, .Random, .Stdio]/' workspace.blood server/package.blood && blood pkg lock`

That stop is also a nice first meeting with Blood: a library cannot get a new right unless you write it down.

## Run it

```bash
make build                    # makes code from the schema, then compiles
make run                      # installs it, and starts it under hero_proc

blood_notes add "hello"       # 0001
blood_notes list              # 0001  hello
blood_notes --health          # blood_notes is well
make test-integration         # all good
```

It can be called as JSON too, without one more line of code:

```bash
curl -s --unix-socket ~/hero/var/sockets/local/hero_router/rpc.sock \
  http://localhost/local/blood_notes/api/notes/rpc -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"note_list","params":{}}'
# {"id":1,"jsonrpc":"2.0","result":["0001"]}
```

## Read it

**The schema** says what is stored and what can be called. In `services/blood_notes/oschemas/notes/`:

```text
# A short text to keep. [rootobject]
Note = {
  text:   str @nonblank @index
  pinned: bool @index          # set by note_pin
}

service NotesService {
  version:     "0.1.0"
  description: "Notes: short texts, and which of them are pinned."

  note_pin(note_sid: str) -> Note # sets pinned=true; -32002 if missing
}
```

`[rootobject]` gives it an id and a table. The methods `note_set`, `note_list`, `note_delete` and others are made for you.

**The method** that is yours, in `server/notes_live.blood`:

```blood
pub layer NotesApi.Live: NotesApi needs { sql.Db, store.Place, std.sys.Clock } {
    fn note_pin(note_sid: str) -> Note fails { rpcbin.Fault } {
        let n = store.get<Note>(note_sid)?
        n.pinned = true
        store.put(n)?
    }
}
```

The first line says all that it may touch: the database, the place of the rows, and the clock. Not the network, and not your files.

## Change it

1. Add a field or a method to the schema.
2. `make build`. It makes the types, the client and the list of methods anew. A method that you did not write yet answers that it is not made.
3. Write the method. `make test` runs the tests in `*_tests.blood` beside the code.

## What is where

```text
<repo>/
├── hero_repo.toml, workspace.blood, package.lock, Makefile
├── services/<name>/           the contract: what goes in the program
│   ├── service.otoml
│   ├── oschemas/<domain>/     what can be called
│   └── happs/, flows/         the screens and the flows, if any
├── server/                    the one Blood package, with a main
│   ├── main.blood             yours: wiring and the service's own commands
│   ├── <domain>_live.blood    yours: the methods
│   ├── <domain>_rules.blood   yours: what a row must obey
│   ├── gen/                   made by oschema, not in Git
│   └── stamp.blood            made by make, not in Git
├── ui/                        the window, optional: a program of its own
├── lib.mk                     where the shared libraries come from: the newest of the branch
└── integration_test/run.sh
```

## Rules that help

1. **The contract comes first.** Change the schema, then the code.
2. **Never edit `gen/` or `lib/`.** They are made anew by each build. Change the schema, or the library in `blood_lib`.
3. **Only `rpc_bin.sock`.** No HTTP and no JSON in a service. The router does that.
4. **Another name is another service.** The name is part of the id of each method.
5. **Two services with the same line?** Then it belongs in `blood_lib`.

For a larger example, read `blood_planner`: 14 domains, most of them stored.

## Take it away

```bash
blood_notes --delete && rm ~/hero/bin/blood_notes
rm -r ~/hero/code/blood_notes ~/hero/var/blood_notes     # the code, and the data
```
