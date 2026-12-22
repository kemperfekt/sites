---
title: "SOPS"
description: "What is SOPS? A tool that encrypts secrets so they can be stored safely in a Git repository."
match: ["SOPS"]
sourceHash: "8ac252dca5a55b9d"
machineTranslated: true
---

SOPS encrypts configuration files so that only the values become unreadable, while the field names and the structure remain visible. This means secrets such as API keys can live in the repository, versioned and reviewable, without anyone seeing them in plain text.

It is like a bank safe deposit box with an inventory list. Everyone can see that there are three documents in the box and what they are called, but only the person with the key can read them.

What matters is who holds the key. In a {{< g "gitops" >}}GitOps{{< /g >}} setup, the cluster decrypts things itself, and the key is ideally provided automatically, not copied by hand.
