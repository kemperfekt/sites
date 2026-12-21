---
title: "Terraform"
description: "What is Terraform? A tool for infrastructure as code that creates servers, networks and services from configuration files."
match: ["Terraform"]
sourceHash: "6e0f74e1e25f2f4f"
machineTranslated: true
---

Terraform describes infrastructure as code: servers, networks, firewall rules and access live in text files. Terraform compares this description with what exists at the provider, shows the difference as a plan and applies it after approval.

It is a bit like a construction plan with a bill of materials. Before the first step, the site manager can see what will be built, what will be changed and what will be torn down. Without a plan, you end up with a house that no one can describe exactly any more.

Terraform stores the current state in a state file. It does not belong in the repository, but in protected storage, because it can contain sensitive values.

The image falls short in one place: a house is built once. At fruehlux, the whole cluster is created anew as needed from the same plan, without manual work.
