---
title: "Terraform"
description: "What is Terraform? A tool for Infrastructure as Code that creates servers, networks and services from configuration files."
match: ["Terraform"]
sourceHash: "2508873fbad60bb9"
machineTranslated: true
---

Terraform describes infrastructure as code: servers, networks, firewall rules and access rights are written in text files. Terraform compares this description with what exists at the provider, shows the difference as a plan, and applies it after approval.

It is a bit like a blueprint with a bill of materials. Before the first step, the site manager can see what is being built, what is being altered and what is being torn down. Without a plan, you end up with a house that nobody can describe precisely any more.

Terraform stores the current state in a state file. It does not belong in the repository, but in protected storage, because it can contain sensitive values.
