# When It Does Not Work

| You see | It means | Do |
|---|---|---|
| 404 with a list of names, sometimes after minutes | there is no program with that name in the repo; the farm first built the newest commit to be sure | take a name from the list |
| 404, branch not found | wrong name of the repo or branch | check the address |
| 422 | not made for that computer | Blood: use `intel` |
| 502 | the build failed | read its log on the page of the farm |
| 504 | the build takes longer than 10 minutes | ask again: it goes on in the meantime |
| nothing for a while | it waits for a build | add `wait=false` to get an answer at once |
| `zstd: unsupported format` | the answer was a message, not a program | run `curl` with `-f`, or look at the answer |
| `not found` when the program starts, on Alpine | a Blood program needs Ubuntu or Debian | use one of those |
