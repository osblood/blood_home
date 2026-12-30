# Minimal Local Hero in Blood (OpenRouter-Only Staging Package)

> **Status:** Private staging bundle inside `blood_code/blood_home` on Forge. Ready for public GitHub export once approved.

Run a self-contained local Hero workspace written in [Blood](https://github.com/anomalyco/blood) (`0.0.26`) on Linux (`x86_64`) or macOS (`arm64` / `x86_64`) with **zero external Hero cloud dependencies**. All AI model calls route exclusively through **OpenRouter** (`OPENROUTER_API_KEY`).

## What Is Included

| Binary | Role |
|---|---|
| `hnav` | Hero Navigator native GPU desktop shell |
| `hlab`, `hlab_ui` | Local workstation and service CLI + desktop UI |
| `hoffice` | Native Office suite with lossless directory-based `.hflow` export/import |
| `hplanner`, `hplanner_ui` | Projects, boards, plans, and `.hflow` export/import |
| `hcommunicator`, `hchat`, `hmail`, `hcal`, `hcontacts` | Local-first communicator over binary RPC with signed groups and shared resources |
| `hfoundry`, `hfoundry_ui` | Local SQLite-backed Hero Foundry repository server and UI |

## Quick Start (Linux & macOS)

1. Install Blood `0.0.26`, build the minimal local bundle, and install binaries to `~/hero/bin`:

```bash
bash release/minimal_local_hero/install.sh
```

2. Configure your OpenRouter API key (the only external credential required) either directly inside Hero Navigator (`hnav` -> `Settings` -> `AI Provider (OpenRouter)`, saved locally with `chmod 600` to `~/.config/hero-blood/openrouter.env`) or by copying the env template:

```bash
cp release/minimal_local_hero/openrouter.env.example ~/.config/hero-blood/openrouter.env
# Edit ~/.config/hero-blood/openrouter.env and set OPENROUTER_API_KEY
```

3. Start the minimal local services and launch Hero Navigator:

```bash
bash release/minimal_local_hero/run.sh
```

To stop local services cleanly:

```bash
bash release/minimal_local_hero/run.sh --stop
```

## License

Licensed under the OurWorld Open Source License, Version 2.0 (`OWOSL-2.0`; see `LICENSE` and `NOTICE` in the repository root).
