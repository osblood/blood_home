# How a Call Travels

**Every call ends on the same socket, whoever makes it.** A window, a script, an agent, another Hero: they all reach the same methods, and the service asks each time who is calling.

![How a call travels to a Blood service](../svg/01_call_path.svg)

There are two ways in:

- **Binary**, straight to `rpc_bin.sock`, for programs in Blood or Rust with a generated client. The windows and the command lines do this.
- **JSON**, through `hero_router`, for all else. The router asks the service for its definitions once, and turns each call into a binary one.

A Blood service has no web server and no JSON inside. That keeps it small, and there is one place that guards the door.

## Where the sockets are

A socket here is a file that a program listens on. All of them have the same form:

```text
$PATH_SOCKETS/<location>/<service>/<role>.sock
```

| Part | Meaning | Example |
|---|---|---|
| `$PATH_SOCKETS` | the root, `~/hero/var/sockets` when not set | `~/hero/var/sockets` |
| `<location>` | `local` for this machine; another Hero is its own key | `local` |
| `<service>` | the name of the service | `blood_whiteboard` |
| `<role>` | `rpc_bin` for the binary protocol. `rpc` is HTTP, on the router and on Rust services | `rpc_bin` |

A service has one `rpc_bin.sock` for all its domains. It is there while the service runs.

## Call it as JSON

```bash
S=~/hero/var/sockets/local/hero_router/rpc.sock
curl -s --unix-socket $S http://localhost/local/blood_whiteboard/api/system/rpc \
  -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"health","params":{}}'
```

- **The domain is in the address, not in the method.** `health` is right. `system.health` gives `unknown method system.system.health`.
- The domains of the whiteboard are `board`, `canvas`, `session`, `share`, `system`, `talk` and `users`.
- The name in the address is that of the service (`blood_whiteboard`), not of the program (`hboard`).

## What can I call?

Each program carries its own description, in OpenRPC, made from its schemas:

```bash
curl -s --unix-socket $S http://localhost/api/catalog/rpc -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"catalog_domain_openrpc",
       "params":{"dom":{"location":"local","service":"blood_whiteboard","domain":"system"}}}'
```

The answer is the document as a JSON string.

## Who may call

1. The caller opens a session at the router, and sends it along with each call.
2. The service asks the router whose session that is. It keeps the answer for 30 seconds.
3. The service decides: `may_call` in its code is closed, unless somebody opened a method.

An agent goes through the same door as you, so it can never do more than what it was given.

## What a caller can count on

| | |
|---|---|
| The same as in Rust | method ids, packing, sessions, stored files, live streams, and the standard commands |
| Largest call | 64 MB on a socket of this Hero, 2 MB from elsewhere |
| Not there yet | rights by group, and `ready`: a service cannot say that it is still starting |
| Another version | an unknown method is an error. A client does not adapt |

## If a call fails

| What you see | What to do |
|---|---|
| `socket_absent ... not running` | the service is down: `hboard --start` |
| `surface_not_declared` | the `hero_repo.toml` of the repo does not declare it |
| `unknown method <domain>.<method>` | there is no such method, or the domain stands in the method too |
| `definitions_unknown` | the service did not give its definitions: run `make gen` and build again, then wait a minute |
