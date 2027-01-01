# Look Around, or Open It as a Drive

**The same addresses are folders.** Start at the top and follow the names:

```bash
curl https://builds.twin.tf/latest/development/
curl https://builds.twin.tf/blood_code/
curl https://builds.twin.tf/blood_code/blood_planner/development/linux-x86_64/
```

- In a browser the same address shows a list.
- As a network drive: connect to `https://builds.twin.tf/` (WebDAV). In the Finder that is *Go, Connect to Server*. It is for reading only.
- A download that broke off goes on with `curl -C - -O <address>`.
- To fetch an app only when it changed: `curl --etag-save hplanner.tag --etag-compare hplanner.tag -fsSLO <address>`.

**Apps of a repo that is not public are not there, unless we opened them for download.** Then you get the program, and not the source. The others you see in the app of the build master, when you may use it.
