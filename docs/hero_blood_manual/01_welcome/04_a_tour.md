# A Tour of the Apps

**Every app has a short name that starts with `h`, with two exceptions.** Type the name with `--help` to see what it can do.

## Work

| App | What you do with it |
|---|---|
| **`hplanner`** | Projects, boards, plans, money and time. It is also our example of a complete service |
| **`hbiz`** | Customers, deals, contracts, invoices, the books, and people. Our largest contract for one business: 13 domains and close to 800 methods |
| **`hboard`** | Whiteboards for several people at once: items, connectors, comments, votes and versions |
| **`hcommunicator`** | Contacts, calendar, mail and messages, between Heroes. Its windows are `hmail`, `hchat`, `hcal` and `hcontacts` |

## Documents

| App | What you do with it |
|---|---|
| **`hoffice`** | Opens and edits Word, Excel and PowerPoint files, reads PDF, and writes PDF. An agent can edit the same document while you look at it |
| **`hdocs`** | Makes a book of a folder of Markdown: HTML, ebook, EPUB, PDF, Word |
| **`hpub`** | Finds the books in your repositories and publishes them as web pages |

![A document in hoffice](../images/hoffice_word.png)

![A spreadsheet in hoffice](../images/hoffice_sheet.png)

## Code

| App | What you do with it |
|---|---|
| **`hfoundry`** | Peer-to-peer code management: repositories, issues and boards that go from Hero to Hero, with their whole history |
| **`hcode`** | A workbench: files, changes, jobs, logs and skills |
| **`hbuildmaster`** | Builds apps and books, keeps the logs, and can try the result in a clean container |
| **`hoschema`** | Turns a schema into Blood code |

## Agents and flows

| App | What you do with it |
|---|---|
| **`hagent`** | An agent with a name and a job. What it wants to write or send waits for your yes, and you see exactly what it would send |
| **`hreflex`** | Runs flows: scripts with steps, which are checked first. After a crash it knows what was sent and what was not |

## Search

| App | What you do with it |
|---|---|
| **`hindex`** | Finds words in all your texts, also when you type them wrong. The service is called `blood_indexer` |
| **`hembed`** | Turns a text into numbers by what it means, for search, sorting and comparing. The models run on your own machine. The service is called `blood_embedder` |

## What holds it together

| App | What you do with it |
|---|---|
| **`hnav`** | The Navigator: one window for the screens of all services, on this Hero and others |
| **`hlab`** | Installs, builds, updates and starts 22 of the apps. The newest ones are not on its list yet |
| **`hproxy`** | The way in from the web: gives a name to a service or a folder, and lets visitors in. It serves our own sites |
| **`hrouter`** | The router in Blood. It was developed in Rust first, and does the work on one of our own Heroes |
| **`hproc`** | Keeps services running, does jobs, and holds the logs. It was developed in Rust first, and does the work on our own Heroes. A new install brings this one; a Hero that has the one in Rust keeps it |

![The Navigator](../images/hnav.png)

Which repo makes which app: [The Repos](../06_community/02_the_repos.md).
