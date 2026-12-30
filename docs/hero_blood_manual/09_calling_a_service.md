# Calling a Service

A Blood service has one socket, `rpc_bin.sock`, which carries the **full binary protocol**. Callers have two ways in:

- **Binary**, straight on `rpc_bin.sock`, from a client that speaks the protocol (a Blood or Rust client, or `hboard --health`).
- **OpenRPC JSON**, through **hero_router** at `/local/<service>/api/<domain>/rpc`. This is the backwards-compatible path: the same methods, described by OpenRPC, which the router maps onto the binary socket.

![How a call reaches a Blood service](svg/01_architecture.svg)

## Socket paths

A socket path is the file path of a Unix domain socket: a file in the file system that a program listens on, and that clients connect to.

Every Hero socket has the same form:

```text
$PATH_SOCKETS/<location>/<service>/<role>.sock
```

| Part | Meaning | Example |
|---|---|---|
| `$PATH_SOCKETS` | the root; defaults to `~/hero/var/sockets` | `~/hero/var/sockets` |
| `<location>` | `local` for this machine; another Hero is its own key | `local` |
| `<service>` | the name of the service | `blood_whiteboard` |
| `<role>` | the protocol on it: `rpc_bin` for the binary protocol, `rpc` for HTTP/OpenRPC on Rust services | `rpc_bin` |

So the binary socket of `blood_whiteboard` on this machine is:

```text
~/hero/var/sockets/local/blood_whiteboard/rpc_bin.sock
```

The router's socket is `~/hero/var/sockets/local/hero_router/rpc.sock`.

The path says where the socket is, not what a call does. The domain and the method are in the call itself: on the router's side in the URL (`/api/<domain>/rpc`), and on the binary side in the method id.

A service has one `rpc_bin.sock` for all its domains. The socket file is created when the service starts and removed when it stops.

## The OpenRPC way, through hero_router

The path `/api/<domain>/rpc` is the OpenRPC endpoint; the router maps it onto `rpc_bin.sock`. The router's socket is `~/hero/var/sockets/local/hero_router/rpc.sock`. The address of a method is:

```text
/local/<service>/api/<domain>/rpc        method: the name inside the domain
```

```bash
S=~/hero/var/sockets/local/hero_router/rpc.sock
curl -s --unix-socket $S http://localhost/local/blood_whiteboard/api/system/rpc \
  -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"health","params":{}}'
# {"id":1,"jsonrpc":"2.0","result":{"boards":8,"items":42,"uptime":1134,"users":1,"version":"0.1.0","workspaces":1}}
```

Two things to know:

- **The domain is in the path, not in the method.** `method` is `health`, not `system.health`. A wrong form gives `unknown method system.system.health`.
- The domains of a service are the folders in its `oschemas/`: for `blood_whiteboard` they are `board`, `canvas`, `session`, `share`, `system`, `talk` and `users`.

On loopback over TCP, the router answers only its own account. Over the socket it works for everyone who can open it.

## Which services answered

Checked on 29 December 2026, on this Hero:

| Service | Program | Status in hero_proc | Answers through hero_router |
|---|---|---|---|
| blood_whiteboard | `hboard` | running | yes: `ping` true, `health` returns the counts |
| blood_planner | `hplanner` | running | yes: the router reaches it, and refuses an unknown method |
| blood_business | `hbiz` | running | yes: the router reaches it |
| blood_code | `hcode` | running | yes: the router reaches it |
| blood_foundry | `hfoundry` | running | yes: the router reaches it |
| blood_communicator | `hcommunicator` | running | yes: the router reaches it |
| blood_office | `hoffice` | running | yes: the router reaches it |
| blood_lab | `hlab` | running | no: the router says the surface is not declared |
| blood_publisher | `hpub` | running (30 December) | yes: `site_check` gives its answer |

"Reaches it" means the router answered with a method error from the service, not with a socket error. Those services were not called with a full method list, so their own methods were not all tested.

## The binary way

```bash
~/hero/bin/hboard --info --json      # name, version, commit
~/hero/bin/hboard --health           # asks the running service
```

These are the standard words of chapter 7. They use `rpc_bin.sock` underneath, the full binary protocol. A raw HTTP request to that socket gets nothing back, which is correct: it is not HTTP.

The binary socket is what every caller of a Blood service ends up on, whether it came in as JSON through the router or as binary from a Rust or Blood client.

## The OpenRPC description

The router serves the OpenRPC document of every domain. It is the same description as a Rust service gives, and it comes from the program itself: `blood_oschema` writes it when the program is built, and it is carried in the program with the schemas.

```bash
S=~/hero/var/sockets/local/hero_router/rpc.sock
curl -s --unix-socket $S http://localhost/api/catalog/rpc -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"catalog_domain_openrpc",
       "params":{"dom":{"location":"local","service":"blood_whiteboard","domain":"system"}}}'
# result: the OpenRPC 1.3.2 document of blood_whiteboard.system, as a JSON string
```

`catalog_service_list` on the same socket lists the Blood services with their domains and method counts.

The command `hero_router spec <service>` does **not** find Blood services yet. It looks for the Rust way of serving a spec (a `rpc.sock` with HTTP), which a Blood service does not have. Use `catalog_domain_openrpc` until `spec` learns the carried document.

## Through MCP

No MCP server for hero_router was used in this check, so this manual does not claim that path works for Blood services.

## What a caller can rely on

From `blood_service/references/compatible.md`: the method ids, the packing, the stored SQLite files and the standard commands match the Rust services. Known gaps are calls over 2 MB, `ready` in INFO, rights by group, and `export`, `seed`, `apply` and `plan`, which answer "not made yet". An unknown method is an error, and a client does not adapt to another version.

## If a call fails

| What you see | What to do |
|---|---|
| `socket_absent ... not running` | the service is down: `hboard --start` |
| `surface_not_declared` | the repo's `hero_repo.toml` does not declare the surface: fix the manifest |
| `unknown method <domain>.<method>` | the method is not in the service, or the domain is in the path |
| `definitions_unknown` | the service did not give its definitions: run `make gen` and build again, then wait a minute |
