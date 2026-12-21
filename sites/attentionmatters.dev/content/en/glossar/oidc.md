---
title: "OpenID Connect (OIDC)"
description: "What is OIDC in CI pipelines? A process that lets a pipeline sign in with a cloud provider without a stored key."
match: ["OIDC"]
sourceHash: "007daefe2e1ad424"
machineTranslated: true
---

OpenID Connect, or OIDC for short, is a standard for identities. In CI pipelines, it allows a workflow to sign in with a cloud provider without a permanent key being stored anywhere. For each run, the pipeline receives a short-lived, signed token, and the provider checks which repository it came from and which branch it was run from.

It is like a visitor badge at the gate. Instead of handing out a master key, the gate calls the host, checks the invitation, and issues a badge that expires at the end of the day.

Because nothing permanent exists, nothing permanent can be stolen either. The permissions are tied to a role with tight conditions.

There is one point where the picture falls short: the gate has to trust the host. With OIDC, that trust anchor is the connection, set up once, between GitHub and the provider.
