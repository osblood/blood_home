# Safety

**Inside an app, a script begins with nothing.** It cannot open a file, reach the network or start a program, because there are no words for it. The app adds its own functions one by one.

## What the engine looks after

| A script tries | What happens |
|---|---|
| a loop without an end | it stops when its steps are used up |
| to fill the memory | it is refused before the memory is taken |
| a function that calls itself for ever | it stops at 128 deep |
| a number that grows too large, or a place that is not in the list | an error with its line. The app goes on |
| a search pattern that takes very long | its work is counted in steps too |

## What you have to look after

- **Your own functions.** When you give a script a function that writes a file, then it can write files. Check what comes in, and give as little as you can.
- **A function of yours that hangs.** The engine counts the steps of the script, not those of your function.
- **The memory of the whole program.** It can become about three times the limit that you give. Do you want at most 200 MB? Then give a script 64 MB.
- **Who may see what.** When a script of Ann gets hold of something of Bob, the engine does not know that this is wrong. Your function has to check.

Nobody from outside has looked at this yet.

## The command has no such walls

`bloodscript FILE.bs` can read and write all that you can, and start programs. **Do not run a script of a stranger with it.** The limits `--max-steps` and `--max-memory` stop it from running on, and do not keep it away from your files.

## Good limits for a rule of somebody else

| Limit | Without you | For a small rule |
|---|---|---|
| steps | 1,000,000 | 250,000 |
| memory | 64 MB | 8 to 16 MB |
| length of one text | 1 MB | 64 KB |
| length of the script | 1 MB | 16 to 256 KB |
