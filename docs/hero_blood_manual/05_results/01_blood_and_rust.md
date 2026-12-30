# Blood and Rust, Measured

**On most of what we measured, Blood did the same work with less processor time. On some things Rust is better, and those are here too.**

We could compare, because we had each service twice: in Rust, in use for a while, and in Blood, new. Same methods, same calls, same machine. All numbers are from 30 December 2026.

![Blood against Rust, how many times better](../svg/09_results.svg)

> **Do not read this as "Blood is faster than Rust".** Our Rust programs are compiled to be small (`opt-level = "z"`), not fast. The Blood ones were written later, by people who knew the first version. And the machine was busy with other work. It says how *these* programs compare, and no more.

## The router

It takes a JSON call, looks who is calling, and passes it on as a binary one.

| | Rust | Blood | |
|---|--:|--:|--:|
| Small call, 64 connections, per second | 1,928 | 21,698 | **11.3×** |
| Small call, 1 connection, per second | 735 | 3,303 | **4.5×** |
| Answer of 64 kB, 8 connections, per second | 858 | 2,214 | **2.6×** |
| Processor time for a call, at 64 connections | 693 µs | 95 µs | **7.3×** less |
| Memory at rest | 184 MB | 49 MB | **3.8×** less |
| Size of the program | 141 MB | 24 MB | **5.9×** less |
| Release build, from nothing | 585 s | 27 to 34 s | |
| Processor at rest | **0%** | 1.4% | Rust better |
| Threads | **12** | 224 | Rust better |

785,412 answers were read, and none was wrong. The build times are not of equal programs: the one in Rust also holds a user interface and has about 85,000 lines, against 35,000 longer ones in Blood.

## The proxy

It lets web visitors in. Here processor time says most.

| | Rust | Blood | |
|---|--:|--:|--:|
| 100 bytes, 8 visitors, processor time | 325 µs | 69 µs | **4.7×** less |
| 1 MB, 8 visitors, processor time | 1,533 µs | 577 µs | **2.7×** less |
| 20 kB of text, packed, processor time | 1,229 µs | 87 µs | **14.2×** less |
| ... and how small it was packed | **3.4 kB** | 4.8 kB | Rust better |
| 100 bytes, 8 visitors, per second | 4,910 | 12,394 | **2.5×** |
| 100 bytes, 64 visitors, per second | 12,800 | 15,360 | **1.2×** |
| Size of the program | 35.7 MB | 9.2 MB | **3.9×** less |
| Memory after the load | **32.8 MB** | 79 MB | Rust better |

1,213,528 answers were read, and none was wrong. Not measured: TLS, HTTP/2, and visitors who are far away.

## The flows

`hreflex` checks and runs scripts. We compared it with two builds of the Rust one: the published build, and one for this machine (glibc), which is the faster of the two.

| Per second | Rust, published | Rust, glibc | Blood | Blood / glibc |
|---|--:|--:|--:|--:|
| Ping, 1 caller | 1,974 | 1,866 | 1,876 | 1.0× |
| List 100 flows, 8 callers | 144 | 302 | 672 | **2.2×** |
| Check a flow of 60 steps, 8 callers | 29 | 81 | 159 | **2.0×** |
| Find 50 lines in the log, 8 callers | 28 | 44 | 453 | **10.3×** |
| Run four sums, 16 at once | 30 | 36 | 72 | **2.0×** |
| Run 20 calls in a row, 16 at once | 11 | 11 | 18 | **1.6×** |

| | Rust, published | Rust, glibc | Blood |
|---|--:|--:|--:|
| Size of the program | 107 MB | 110 MB | **23 MB** |
| Memory after the load | **98.9 MB** | 526 MB | 165 MB |
| Disk after the load | 51 MB | 51 MB | 153 MB, with more runs stored |

A ping is the same speed: there the time goes to the way there and back, not to the program.

## Sixteen minutes without a pause

24 callers did everything at once: run, read, check, store, search.

| | Rust, published | Rust, glibc | Blood |
|---|--:|--:|--:|
| Answers | 256,223 | 396,533 | **565,974** |
| Wrong or missing | 4 | 0 | 0 |
| Runs finished | 1,136 | 1,414 | **6,745** |
| Highest memory | **183 MB** | 2,100 MB | 340 MB |
| Disk at the end | **81 MB** | 97 MB | 463 MB |

- **After `kill -9` under load, five times, no stored flow was lost.** That is so for all three.
- **All three get slower as the data grows**, Blood too. Listing flows went from 45 to 10 per second over the 16 minutes.
- **With 128 callers who only ping, Blood was slower** in that test: 642 per second against 5,283. When we measured the two in turns on the same machine, they were equal. We leave the bad number here, because we saw it.

## How it was measured

- Release builds, in containers that differ in one program only.
- The two take turns, Rust, Blood, Blood, Rust, so other work on the machine hits both.
- Each number is the median of four runs. Every answer is read and checked.
- Requests per second went up and down by a factor of up to three between runs. Processor time per request is steadier.

## Do it yourself

The pages with every number, the lowest and highest of each, are written by the tests themselves:

| | |
|---|---|
| Router | [blood_router](https://forge.ourworld.tf/blood_code/blood_router), `docs/performance.md` |
| Proxy | [blood_proxy](https://forge.ourworld.tf/blood_code/blood_proxy), `docs/performance.md` |
| Flows | [blood_reflex](https://forge.ourworld.tf/blood_code/blood_reflex), `docs/performance.md` and `docs/stability.md` |

`make -C integration_tests/e2e performance`, in the router or the proxy, runs them again. You need the Rust program installed beside it. Did we measure something unfairly? [Tell us](../06_community/01_contribute.md).
