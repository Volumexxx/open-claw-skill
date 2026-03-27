# OpenClaw Skill Workspace

This repository is organized as a multi-skill OpenClaw workspace.

## Layout

- `skills/`: repository-managed OpenClaw skills
- `tests/skills/`: tests grouped by skill
- `config/openclaw/`: OpenClaw config examples for loading this repo
- `scripts/`: repo-level helper scripts

## Current Skills

- `ahtv-pk-to-xunlei`: resolve 安徽网络电视台《快乐无敌大PK》 episodes by date expression and prepare 迅雷云盘 ingestion

## Use This Repo With OpenClaw

You can load the skills in this repository from any OpenClaw workspace by adding this repo's `skills/` directory to `skills.load.extraDirs`.

Windows path for this repo:

```text
G:/Projects/open-claw-skill/skills
```

Example config is in `config/openclaw/openclaw.example.json`.

If you want to apply the current repo path to your local OpenClaw config automatically, run:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\use-repo-skills.ps1
```

## Validate

Run all current repo checks:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\validate-repo.ps1
```

This script:

- runs unit tests under `tests/`
- validates every skill under `skills/`
