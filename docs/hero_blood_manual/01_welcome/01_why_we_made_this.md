<!-- mdbooklet:toc -->

<!-- mdbooklet:page-break -->

# Why We Made This

**We saw Blood, and we were in love on day one.**

For more than a year we had been working on Hero OS. That is all our apps together, as one place to work for people and agents: projects, mail, documents, repositories, automation. It is written in Rust. Rust is a fine language, and Hero OS runs on it today.

Then we found [Blood](https://blood-lang.org). An app says in its own code what it needs: this function reads files, that one uses the network, this one can fail in two ways. It compiles in seconds, and what comes out is one small file. We decided to port parts of Hero OS to it, and to see how far it goes.

This manual is about what came of it: **Blood OS, parts of Hero OS written again in Blood.**

## What we like about Blood

| | What it means in our daily work |
|---|---|
| Functions say what they touch | `needs { std.sys.Fs }` stands in the signature. A function without it cannot open a file |
| Failures are in the type | `fails { ... }` says how a call can go wrong, and the compiler asks what you do about it |
| Tests need no mocks library | a test gives a function another file system or another clock, in one line |
| It compiles fast | our router: 27 to 34 seconds for a release from nothing. The one in Rust takes 585, and has more code in it |
| One app at the end | no runtime to install. Ours are a few MB, and the largest service, the router, is 26 MB |
| It is made for agents too | a new project comes with an `AGENTS.md`, and the errors say what to do. We keep a [repo of skills](https://forge.ourworld.tf/blood_code/blood_skills) beside it |

## What we want

- **Show what we made**, also the parts that are not finished.
- **Measure, and say it as it is.** Where Rust is better, it is [in the same table](../05_results/01_blood_and_rust.md).
- **Give something back.** Almost all of it is open, under Apache 2.0. Of our newest apps there is only the program so far. Take a library, a service, or only an idea.

## Who made what

> **Blood is made by [Anomaly](https://anoma.ly)**, and so is blood-web. **PoraUI is made by [Porabuild](https://porabuild.com).** We use their work, with thanks. Blood OS is made by Incubaid NV in Belgium. We are not part of Anomaly or Porabuild, and they did not check or approve what you find here.
