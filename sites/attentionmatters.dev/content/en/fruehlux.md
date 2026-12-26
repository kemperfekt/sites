---
title: "fruehlux"
seoTitle: "fruehlux: a Kubernetes platform from code"
seoDescription: "The cloud platform my AI applications run on: Terraform builds the Kubernetes cluster, CI checks every change, Flux delivers from Git."
outcome: "Runs my applications on a cloud platform built from code."
story:
  - label: "Initial situation"
    text: "Started in February 2026 as a learning project: I wanted to understand a cloud platform from the ground up."
  - label: "Problem"
    text: "My AI projects need a place where they can run safely, cheaply and reproducibly, without me clicking through consoles."
  - label: "Approach"
    text: "Everything immutable from code: Terraform builds the cluster, CI checks every change, Flux delivers from Git. Changes to the platform are made through code."
  - label: "Outcome"
    text: "The infrastructure of my lab. It lets me look under the bonnet and do real research and development, not slides."
layout: "project-page"
mark: "fruehlux"
project: "fruehlux"
description: "Immutable cloud platform on which my AI applications run."
favicon: "/favicons/fruehlux.svg"
repo:
  url: "https://github.com/attentionmatters-dev/fruehlux"
  name: "attentionmatters-dev/fruehlux"
  stack: ["Kubernetes (k3s)", "Terraform", "Flux", "Hetzner Cloud"]
architecture:
  facts:
    type: "Cloud platform"
    runtime: "1 VM, Hetzner Cloud (EU)"
    tech: "Kubernetes (k3s) · IaC · GitOps"
    model: "–"
    gdpr: "Log retention 14 days"
    cost: "≈ 17 € / month"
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
    - { label: "Reliability", norm: "ISO/IEC 25010", text: "Goal: outage reported in ≤ 15 min" }
    - { label: "Security", norm: "ISO/IEC 25010", text: "Goal: 0 critical scan findings per change" }
    - { label: "Flexibility", norm: "ISO/IEC 25010", text: "Goal: rebuild from code, without manual work" }
  source: "Benchmark: DORA State of DevOps Report 2024. Measurement: Blackbox probes from outside, daily export."
sourceHash: "e5e5d2a5183bf4df"
machineTranslated: true
---
