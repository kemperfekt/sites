---
title: "SOPS"
description: "Was ist SOPS? Ein Werkzeug, das Secrets verschlüsselt, damit sie sicher in einem Git-Repository liegen können."
match: ["SOPS"]
---

SOPS verschlüsselt Konfigurationsdateien so, dass nur die Werte unlesbar werden, die Schlüssel und die Struktur bleiben sichtbar. Damit können Secrets wie API-Schlüssel im Repository liegen, versioniert und reviewbar, ohne dass jemand sie im Klartext sieht.

Das ist wie ein Bankschließfach mit Inventarliste. Jeder sieht, dass im Fach drei Dokumente liegen und wie sie heißen, aber nur wer den Schlüssel hat, kann sie lesen.

Entscheidend ist, wer den Schlüssel hält. In einem {{< g "gitops" >}}GitOps{{< /g >}}-Setup entschlüsselt der Cluster selbst, und der Schlüssel wird idealerweise automatisch bereitgestellt, nicht von Hand kopiert.

An einer Stelle hinkt das Bild: Ein Schließfach hat ein Schloss. Eine SOPS-Datei kann für mehrere Empfänger verschlüsselt sein, und eine Prüfung muss sicherstellen, dass der richtige dabei ist.
