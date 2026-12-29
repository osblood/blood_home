# What Hero in Blood Is

Hero is a platform of services that people and agents use together: a whiteboard, a planner, a business register, a code workbench, a repository store, a publisher. **Hero in Blood** is the same platform written in the language Blood, under the organisation `blood_code` on the Forge.

The Blood services keep to the contracts of the Rust services of Hero. A caller cannot tell which of the two answers it, and either can stand in for the other.

## Three things to know

1. **One program per service.** A service is one binary. It holds its server, its command line, its schemas and its screens. You install it, and it can be called, shown and run without a checkout.
2. **Two protocols, one socket.** A service speaks the full binary protocol on `rpc_bin.sock`, and nothing else. For callers that use OpenRPC JSON, `hero_router` serves `/local/<service>/api/<domain>/rpc` and maps each call onto that binary socket. A service never speaks HTTP or JSON itself.
3. **hero_proc keeps it running.** It starts the services, restarts them after a failure and shows their logs. It is not on the path of a call.

![How a call reaches a Blood service](svg/01_architecture.svg)

## Where to read next

| You want to | Chapter |
|---|---|
| know which repo is which | 2 · The organisation |
| get the Blood language | 3 · Getting Blood |
| install all of it from nothing | 4 · Install from scratch |
| install one thing from the Forge | 5 · Install from the Forge |
| build and test a repo | 6 · The standard Makefile |
| use a program on the command line | 7 · The command line |
| understand a service and its window | 8 · Service and window |
| call a service | 9 · Calling a service |
| write a new service | 10 · Writing a service |
