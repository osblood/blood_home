# What Blood OS Is

**Blood OS is a set of programs that together make a place to work, on a machine of your own.** It is not an operating system in the old sense: it runs on Linux or macOS, in your home folder, without root.

## Where it runs today

**Our first test platforms are Linux and macOS, and no others for now.** Linux means an Intel or AMD processor, macOS means a Mac with Apple Silicon. Windows, phones and other machines do not work yet. They will come very fast.

## What you get

You get a planner, whiteboards, an office suite, mail and chat, a business register, a store for repositories, a maker of books, and an agent. People use them in windows. Agents and scripts call the same programs, with the same methods.

![The programs of Blood OS](../svg/02_the_programs.svg)

## A few words you will meet

| Word | Meaning |
|---|---|
| **a Hero** | one install, on one machine, of one person or team |
| **a service** | a program that keeps data and answers calls, such as `hplanner` |
| **a window** | a program that shows a service, such as `hplanner_ui` |
| **the router** | the one door for calls. It knows who calls and what they may do |
| **a happ** | a screen that a service carries with it, and the Navigator shows |
| **a flow** | a small script with steps, checked before it runs |

The full list is in the [glossary](../06_community/04_glossary.md).

## Five ideas it stands on

1. **One binary for each service.** Server, command line, schemas and screens in one file. [More](../03_how_it_works/02_one_binary.md)
2. **The contract comes first.** A schema says what can be called. The code for callers and servers is made from it.
3. **One socket, one protocol.** A service speaks a compact binary protocol. The router makes JSON of it for who wants that. [More](../03_how_it_works/01_how_a_call_travels.md)
4. **Your data is yours.** Rows are in SQLite files in your home folder. Repositories are one file with their whole history.
5. **People and agents use the same doors.** What you can click, an agent can call, within the rights that it has.

## Blood beside Rust

Most services here keep the contract of the Hero service in Rust: the same methods, the same ids, the same stored files. So the two can run beside each other, and we can compare them on the same work. Whiteboards, mail and the agent have a contract of their own.

Two programs of a Blood OS install are the Rust ones: `hero_router`, and `hero_proc`, which keeps the others running. There is a router in Blood too. It does the work on one of our own Heroes since 30 December 2026, but an install does not bring it yet. The proxy that our own Heroes use, `hero_proxy`, is also still the one in Rust.
