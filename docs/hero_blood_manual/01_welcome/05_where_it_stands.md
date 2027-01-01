# Where It Stands

**Blood OS is a research project that we use ourselves. It is pre-alpha.** Things change every day, and some are missing. This page is from 1 January 2027.

## What is in use

- **`hreflex` runs one of our own Heroes.** It took the place of the service in Rust, with its data. One command brings the old one back.
- The other services run on our development machine, beside those in Rust.
- This manual was made with `hdocs`.

## How far each part is

| Part | State |
|---|---|
| planner, business, whiteboard, publisher, book maker | run, with tests against the running service |
| foundry | reads and writes the same files as the one in Rust |
| office | Word, Excel and PowerPoint. Not every feature of those formats |
| communicator | mail, chat and calendar between Heroes. It does not replace the one in Rust: it has another contract |
| agent | answers, reads, and writes after your yes. A coder can work beside you in a folder, and solve a small issue alone up to the question to you. It never made a pull request on a real Forge yet |
| reflex | runs one of our Heroes |
| router | all 22 domains are there, and it is measured and tested. It does the work on two of our own accounts since 30 December 2026 |
| proxy | serves pages and passes calls. It serves five of our own sites, with `https` |
| `hproc`, which keeps services running | all methods are there, and compared with the one in Rust. It does the work on both our Heroes. A new install brings it, unless `hero_proc`, the one in Rust, runs there already |
| `hindex`, search for words | all of it is there, and compared with the one in Rust |
| `hembed`, texts as numbers | all methods and models are there, and compared with the one in Rust on Linux. On a Mac it builds and passes its tests |

## What is missing

- **No security review.** Blood itself says that its cryptography and TLS are unaudited. Do not put this on the open internet with data that matters.
- **The proxy never renewed a real certificate yet.** Asking Let's Encrypt for one was tried with their test service only. It speaks TLS 1.3 and HTTP/1.1, nothing older or newer.
- **Other platforms than Linux and macOS.** These two are our first test platforms. Windows, phones and other machines do not work yet, and will come very fast. Intel Macs cannot work: there is no Blood for them.
- **What `hlab` downloads is for Linux on Intel and AMD, and for a Mac with Apple Silicon.** On Linux it runs on Ubuntu and Debian, not on Alpine. On a Mac the download by `hlab` is new, and not tried much yet. Every app is also there [as a single file](../02_use_it/01_install.md), for both.
- **Rights by group** are not there: a named right works only for admins.

## What we promise

Nothing yet. Formats and names can change. We try to keep your data readable, and to write down here what is true. Do you find a line that is not? [Tell us](../06_community/01_contribute.md).
