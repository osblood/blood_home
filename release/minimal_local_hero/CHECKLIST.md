# Public GitHub Publish Checklist (Held Pending Approval)

Track: https://forge.ourworld.tf/blood_code/blood_home/issues/7

- [x] Minimal bundle scope defined (`blood_lib`, `blood_oschema`, `blood_lab`, `blood_office`, `blood_planner`, `blood_communicator`, `blood_foundry`, `blood_navigator`)
- [x] Hard OpenRouter-only boundary enforced (`OPENROUTER_API_KEY`, `OPENROUTER_BASE_URL`, zero external Hero cloud dependencies)
- [x] Linux + macOS bootstrap installer (`install.sh`) and launcher (`run.sh`) syntax-verified
- [x] License and NOTICE verified 8/8 across all bundle repos (`OWOSL-2.0`, Incubaid NV; added to `blood_lab@96e695e` and `blood_navigator@e085f78`)
- [x] End-to-end local verification passed (`bash release/minimal_local_hero/test_e2e.sh`: fail-closed without key, `run.sh --services-only`, all 3 `blood_*` sockets live, `hnav` `--debug` `0` faults, `run.sh --stop`)
- [ ] Explicit approval from Kristof before creating or pushing to any public GitHub repository
- [ ] Fresh-machine verification on clean Linux and macOS environments with only an OpenRouter key
- [ ] Blood community announcement draft review
