---
title: "OpenID Connect (OIDC)"
description: "What is OIDC in CI pipelines? A method that lets a pipeline sign in with a cloud provider without a stored key."
match: ["OIDC"]
sourceHash: "e9588a6fbc5f69b1"
machineTranslated: true
---

OpenID Connect, or OIDC for short, is an identity standard. In CI pipelines, it allows a workflow to sign in with a cloud provider without any permanent key being stored anywhere. For each run, the pipeline receives a short-lived, signed token, and the provider checks which repository it comes from and which branch it was created on.

It is like a visitor pass at the gate. Instead of handing out a master key, the gate calls the host, checks the invitation, and issues a pass that expires in the evening.

Because nothing permanent exists, nothing permanent can be stolen either. The permissions are tied to a role with narrow conditions.

The trust anchor is the connection between GitHub and the provider, set up once.
