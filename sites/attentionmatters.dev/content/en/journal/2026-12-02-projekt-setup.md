---
title: "Project setup: rules that live in the repository instead of the chat"
date: 2026-12-02
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "setup", "ci", "software-factory"]
sourceHash: "0d2098647e9e303e"
machineTranslated: true
---

## What it was about

Before a cluster is created on fruehlux, the project should be set up the way I run it: Claude implements, I decide and check. Up to now, many agreements only lived in the chat. A new session had to learn them from scratch each time.

In my second project, Klarflux, this way of working is already mature. Story 2 takes it over, deliberately: what has proved itself in two projects becomes a shared building block of my own small “Software Factory”.

## What is now in the repository

- **CLAUDE.md:** hard rules (no secrets, no manual changes to the infrastructure, learn first, then build, no tool attribution) and the way of working: explain first, then build; one question at a time; honest assessments.
- **CONTRIBUTING.md:** how an idea becomes a change, with Definition of Ready and Definition of Done. A story is only finished when its infrastructure can be created and torn down from code and I can explain it.
- **ADR-0012 and docs/factory.md:** a list of the building blocks that fruehlux shares with other projects, with origin and differences. Every pull request says whether it touches one of them.
- **tools/check.sh:** a single entry point for all checks. The same script runs locally, in the pre-commit hook and in CI.
- **Pinned versions and Dependabot:** tools run in fixed versions, updates come every week as a pull request.
- **Folder structure:** the Terraform code for the AWS foundation now lives in `infra/aws-bootstrap/`. The cluster will get its own folder later.

## Why I built it this way

Rules that only live in the chat get lost. That is why they live in the repository, and CI checks what can be checked. All checks have one entry point, so locally nothing runs differently from the pipeline. And what I do the same way across several projects I keep in a list, so the projects do not drift apart unnoticed.

## What I take away from it

A control that is only documented does not have an effect. The hooks do not run at all in my cloud sessions from my smartphone. So CI is what is binding. How checks can also run reliably there, I will look into after the MVP.
