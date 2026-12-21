---
title: "Kubernetes"
description: "What is Kubernetes? A platform that distributes containers across servers, starts them, monitors them and restarts them after failures."
match: ["Kubernetes"]
sourceHash: "f4fe5f1376e43e6c"
machineTranslated: true
---

Kubernetes runs applications in containers. You describe what should be running, for example two instances of a website with certain resources, and Kubernetes makes sure it stays that way: it restarts crashed containers, balances the load and rolls out new versions gradually.

You can think of it like a harbourmaster. He decides which container goes on which ship, and if one goes overboard, he orders a replacement. The shipping company only says what should arrive.

For smaller environments, there are slim distributions such as k3s, which use little memory and still provide the same interface.
