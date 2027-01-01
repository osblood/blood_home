# Questions

## Is this the same as Hero OS?

Hero OS is all our apps together. We developed it in Rust. Blood OS is Hero OS in the language Blood: a large part of it is ported, and it keeps most of the contracts, so the two can work together.

## Will you leave Rust?

We have not decided that. First we want to know what works, and for that we have to use it. On our own Heroes the Blood versions already do a part of the work, and the ones in Rust are kept beside them.

## Is it really an operating system?

No. It runs on Linux or macOS, in your home folder. It is where you work, not what starts your computer.

## Are you part of Anomaly or Porabuild?

No. [Anomaly](https://anoma.ly) makes Blood and blood-web. [Porabuild](https://porabuild.com) makes PoraUI. We are users of their work, and grateful ones.

## Can I use it for real work?

You can try it with a copy of your data. It is pre-alpha, as Blood is, and nobody outside has looked at its security. See [Where It Stands](../01_welcome/05_where_it_stands.md).

## Does it work on Windows?

Not yet. Our first test platforms are Linux and macOS, and no others for now. More will come very fast. There may be a way through WSL, but we did not try it.

## And on a Mac?

Yes, with Apple Silicon and macOS 15. With Linux it is one of our first two test platforms. Take the [package](https://github.com/osblood/blood_release/releases/latest), or build it. Intel Macs cannot work.

## Do I need an account, or the internet?

No account. You need the internet to install and update, and for what goes there by itself, such as an agent that uses a model elsewhere.

## Where is my data?

In `~/hero/var`, in SQLite files. `hlab reset` removes the apps and leaves that folder alone.

## Can I use only one library?

Yes. That is what [blood_lib](https://forge.ourworld.tf/blood_code/blood_lib) is for. It is under Apache 2.0.

## Why a binary protocol, and not HTTP?

Most calls are between apps on the same machine. A small packet over a socket costs less, and the id of a method changes when its form changes, so a mistake shows at once. Who wants JSON gets it from the router.

## How do I remove all of it?

`hlab reset --yes` stops and removes the apps. What is left is `~/hero` with your data and the code, `~/.blood`, `~/.local/blood` and, on Linux, `~/.local/blood-ui`. `hero_router` and `hero_proc` stay until you stop them.
