# What Hero OS and Blood OS Are

**Hero OS is all our apps together: one place to work for people and agents, on a machine that is yours. Blood OS is Hero OS in the language Blood.** It is not an operating system in the old sense: it runs on Linux or macOS, in your home folder, without root.

| Name | What it is |
|---|---|
| **Hero OS** | all the apps together |
| **a Hero** | one machine, or one account on it, with Hero OS on it. It works for one person or one team |
| **Blood OS** | Hero OS, written in Blood. This manual is about it |

## Why we have it

Your mail is at one company, your chats at another, your plans at a third, and now your AI at a fourth. Each keeps a piece of you, and you carry things from one to the other. When one stops or doubles its price, you have a problem. And an AI that sees only what you paste can do little for you.

So we wanted one place that is yours, where all of it is together, and where agents can work with it under your rules.

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="Everything comes in by one door, and your data stays on your machine" -->
![Who comes in, the router, the services and your data](../svg/05_how_it_fits.svg)

1. **You, an agent, a website and another Hero use the same methods.** What you can click, an agent can call.
2. **The router is the one door.** It knows who calls and what they may do.
3. **Each service is one file**, with its server, its commands and its screens. It does one thing and keeps its own data.
4. **`hproc` keeps them running**, and starts one again when it stops.
5. **The data is in files in your home folder.** So you can copy it, and move to another machine.

More in [How a call travels](../03_how_it_works/01_how_a_call_travels.md).

## What makes it different

**Your Hero is your double on the network.** What you have and do is in one place, and your agents work there. The world comes to it, in place of you going to ten companies.

- **Heroes talk with each other**, straight, over the network Mycelium. Each has a key, and that key is its address. At home, rented or hosted makes no difference.
- **Agents live with your data.** They use the same apps as you, with the rights that you give, and ask before something leaves.
- **Any AI model.** The router knows them. Change one, and all else stays.
- **Your old accounts come along.** Gmail, WhatsApp and Telegram are coming soon.

See it move: [the page of Hero OS](https://bloodos.twin.tf/hero-os/).

## Where it runs today

**Our first test platforms are Linux and macOS, and no others for now.** Linux means an Intel or AMD processor, macOS means a Mac with Apple Silicon. Windows, phones and other machines do not work yet. They will come very fast.

## What you get

You get a planner, whiteboards, an office suite, mail and chat, a business register, a store for repositories, a maker of books, and an agent. People use them in windows. Agents and scripts call the same apps, with the same methods.

![The apps of Blood OS](../svg/02_the_programs.svg)

## A few words you will meet

| Word | Meaning |
|---|---|
| **a Hero** | one install, on one machine, of one person or team |
| **a service** | an app that keeps data and answers calls, such as `hplanner` |
| **a window** | an app that shows a service, such as `hplanner_ui` |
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

Underneath there is a choice too. A new install brings the router and the keeper of services in Blood, `hrouter` and `hproc`. Where the Rust ones run already, `hero_router` and `hero_proc`, they stay.
