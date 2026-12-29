# Public GitHub Publish Checklist (Held Pending Approval)

Track: https://forge.ourworld.tf/blood_code/blood_home/issues/7

- [x] Minimal bundle scope defined (`blood_lib`, `blood_oschema`, `blood_lab`, `blood_office`, `blood_planner`, `blood_communicator`, `blood_foundry`, `blood_navigator`)
- [x] Hard OpenRouter-only boundary enforced (`OPENROUTER_API_KEY`, `OPENROUTER_BASE_URL`, zero external Hero cloud dependencies)
- [x] Linux + macOS bootstrap installer (`install.sh`) and launcher (`run.sh`) syntax-verified
- [x] License and NOTICE audited across all 8 bundle repos (`OWOSL-2.0` present in `blood_lib`, `blood_oschema`, `blood_office`, `blood_planner`, `blood_communicator`, `blood_foundry`; **missing `LICENSE` + `NOTICE` in `blood_lab` and `blood_navigator`** -- add before public publish)
- [ ] Explicit approval from Kristof before creating or pushing to any public GitHub repository
- [ ] Fresh-machine verification on clean Linux and macOS environments with only an OpenRouter key
- [ ] Blood community announcement draft review
