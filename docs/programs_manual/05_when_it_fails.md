# When It Does Not Work

| You see | It means | Do |
|---|---|---|
| `there is no NAME for macos-arm64 on development` | no app with that name for your computer | take a name from the list: the same line without names |
| `nothing for linux-arm64 on development` | no apps are made for that computer | use Linux on Intel or AMD, or a Mac with Apple Silicon |
| `nothing for ... on main` | nothing was promoted to that branch yet | leave `--branch` out |
| 404 in the browser | the address is not right | begin at [the top](https://builds.twin.tf/latest/) and follow the names |
| `command not found` after installing | `~/hero/bin` is not in your `PATH` | see [Download an App](01_download.md) |
| `not found` when the app starts, on Alpine | a Blood app needs Ubuntu or Debian | use one of those |
| a window does not open on Linux, and names a library | the libraries of a desktop are missing | `hlab` gives the `apt-get` line for them |
| your push is not there after ten minutes | it waits, or it does not build | `hbuildmaster builds OWNER/REPO` |
