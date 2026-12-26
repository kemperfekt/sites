---
title: "fruehlux"
seoTitle: "fruehlux: Kubernetes-Plattform aus Code"
seoDescription: "Die Cloud-Plattform, auf der meine KI-Anwendungen laufen: Terraform baut den Kubernetes-Cluster, CI prüft jede Änderung, Flux liefert aus Git aus."
outcome: "Betreibt meine Anwendungen auf einer aus Code aufgebauten Cloud-Plattform."
story:
  - label: "Ausgangslage"
    text: "Im Februar 2026 als Lernprojekt gestartet: Ich wollte eine Cloud-Plattform von Grund auf verstehen."
  - label: "Problem"
    text: "Meine KI-Projekte brauchen einen Ort, an dem sie sicher, günstig und reproduzierbar laufen, ohne dass ich mich durch Konsolen klicke."
  - label: "Lösungsansatz"
    text: "Alles unveränderlich aus Code: Terraform baut den Cluster, CI prüft jede Änderung, Flux liefert aus Git aus. Änderungen an der Plattform erfolgen über Code."
  - label: "Outcome"
    text: "Die Infrastruktur meines Labors. Sie lässt mich unter die Haube schauen und echte Forschung und Entwicklung machen, keine Folien."
layout: "project-page"
mark: "fruehlux"
project: "fruehlux"
description: "Unveränderliche Cloud-Plattform, auf der meine KI-Anwendungen laufen."
favicon: "/favicons/fruehlux.svg"
repo:
  url: "https://github.com/attentionmatters-dev/fruehlux"
  name: "attentionmatters-dev/fruehlux"
  stack: ["Kubernetes (k3s)", "Terraform", "Flux", "Hetzner Cloud"]
architecture:
  facts:
    type: "Cloud-Plattform"
    runtime: "1 VM, Hetzner Cloud (EU)"
    tech: "Kubernetes (k3s) · IaC · GitOps"
    model: "–"
    gdpr: "Log-Retention 14 Tage"
    cost: "≈ 17 € / Monat"
  decisions:
    - { label: "Single-Node-Kubernetes statt Managed Service", adr: "ADR-0009", url: "https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0009-k3s-on-hetzner-cloud.md" }
    - { label: "GitOps, Secrets mit SOPS", adr: "ADR-0017", url: "https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0017-gitops-with-flux-and-sops.md" }
    - { label: "Observability out-of-cluster", adr: "ADR-0034", url: "https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0034-metrics-stack-on-synology.md" }
  security:
    - { label: "Threat Model öffentlich", url: "https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Security Scans in der CI", url: "https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/quality.md" }
    - { label: "Kurzlebige Credentials (OIDC)", adr: "ADR-0014", url: "https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0014-ci-credentials-and-apply-pipeline.md" }
performance:
  quality:
    - { label: "Zuverlässigkeit", norm: "ISO/IEC 25010", text: "Ziel: Ausfall in ≤ 15 min gemeldet" }
    - { label: "Sicherheit", norm: "ISO/IEC 25010", text: "Ziel: 0 kritische Scan-Findings je Änderung" }
    - { label: "Flexibilität", norm: "ISO/IEC 25010", text: "Ziel: Neuaufbau aus Code, ohne Handarbeit" }
  source: "Benchmark: DORA State of DevOps Report 2024. Messung: Blackbox-Probes von außen, täglicher Export."
---
