<div align="center">

<img src="i-have-skills_Header_v0.1.png" alt="I Have Skills — a collection of portable AI agent skills" width="100%">

# I Have Skills

**A portable collection of personal and community-built AI agent skills for use across coding harnesses.**

</div>

## Purpose

I Have Skills is the source of truth for reusable instructions, workflows, scripts, and references that can be shared across projects and adapted to different AI coding agents.

- Keep skills harness-agnostic whenever possible.
- Separate original skills from third-party skills.
- Preserve attribution, source revisions, and licenses.
- Put harness-specific installation or translation logic in `adapters/`.

## Repository layout

```text
i-have-skills/
├── skills/
│   ├── personal/          # Skills authored or substantially maintained by Meet
│   └── community/         # Third-party skills preserved with attribution
├── adapters/              # Harness-specific installation and compatibility notes
├── templates/skill/       # Starter files for a new skill
├── docs/                  # Format and maintenance guidance
└── registry.yaml          # Searchable index of all skills
```

## Skill contract

Each skill lives in its own directory and should include:

- `SKILL.md` — the instructions an agent reads.
- `skill.yaml` — portable metadata, ownership, compatibility, and provenance.
- Optional `scripts/`, `references/`, `assets/`, and `tests/` directories.

Third-party skills must retain their original copyright and license files. Their `skill.yaml` must record the upstream URL and pinned revision so changes remain auditable.

## Add a skill

1. Copy `templates/skill/` into `skills/personal/<skill-id>/` or `skills/community/<skill-id>/`.
2. Write the skill instructions in `SKILL.md`.
3. Complete `skill.yaml`, including provenance for community skills.
4. Add the skill to `registry.yaml`.
5. Add or update a harness adapter only when the skill needs harness-specific behavior.

## Portability

The canonical skill stays under `skills/`. Adapters may copy, link, or translate it into the directory layout expected by a particular harness, but generated copies should not become the source of truth.

## Status

The repository structure is ready. Skills and harness adapters will be added as they are collected.

## Included skills

| Skill | Origin | Purpose |
|---|---|---|
| [i-have-adhd](skills/community/i-have-adhd/) | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | ADHD-friendly output and execution style |
| [frontend-design](skills/community/frontend-design/) | [anthropics/skills](https://github.com/anthropics/skills) | Distinctive, intentional frontend design |
| [docker-compose-workshop](skills/community/docker-compose-workshop/) | [14-848 Cloud Infrastructure](https://github.com/14-848-Cloud-Infrastructure/docker-compose) | Docker Compose fundamentals through a WordPress/MySQL lab |
| [google-resume-review](skills/personal/google-resume-review/) | Meet Bhatt | Workshop-informed technical resume review with evidence-gathering questions |
| [changelog-release](skills/personal/changelog-release/) | Meet Bhatt / [Project Linea](https://github.com/Meet2304/Project-Linea) | Add and verify Linea changelog release sections |
| [forma-higher-leadership](skills/personal/forma-higher-leadership/) | Meet Bhatt / Forma | Turn a senior leader interview transcript into bullet answers on the `Higher Leadership` tab of the Forma discovery sheet |
| [forma-department-head](skills/personal/forma-department-head/) | Meet Bhatt / Forma | Turn a department head interview transcript into bullet answers on the `Department Heads` tab of the Forma discovery sheet |
| [forma-employee](skills/personal/forma-employee/) | Meet Bhatt / Forma | Turn an employee interview transcript into bullet answers on the `Employee` tab of the Forma discovery sheet |
| [forma-ai-workflow-vendor](skills/personal/forma-ai-workflow-vendor/) | Meet Bhatt / Forma | Turn an AI workflow vendor interview transcript into bullet answers on the `Companies that sell AI worflows to companies` tab of the Forma discovery sheet |
