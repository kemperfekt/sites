---
title: "Kubernetes"
description: "What is Kubernetes? A platform that spreads containers across servers, starts them, monitors them, and restarts them if they fail."
match: ["Kubernetes"]
sourceHash: "a861b9c8735381e1"
machineTranslated: true
---

Kubernetes runs applications in containers. You describe what should be running, for example two instances of a website with certain resources, and Kubernetes makes sure it stays that way: it restarts crashed containers, balances the load, and rolls out new versions step by step.

You can think of it as a harbour master. He decides which container goes on which ship, and if one falls overboard, he orders a replacement. The shipping company only says what should arrive.

For smaller environments, there are slim distributions such as k3s, which use very little memory and still offer the same interface.

The image breaks down in one place: a harbour master works with many ships. fruehlux runs on a single server, and if that fails, only a quick rebuild from code helps.
