---
title: "From five websites to one"
description: "How five planned landing pages became a bilingual Hugo website, with a container delivered by GitOps and translated by workflow."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
sourceHash: "34a0e7b97cce30d4"
machineTranslated: true
---

## Context

Five websites that share almost everything are four too many. For the Attention Matters brand, there was a design system with logo, colours, fonts and a page template, and several domains were meant to get a landing page from it: attentionmatters.dev and the projects klarflux, halokline, fruehlux and WuffChat. ADR-0018 planned a separate repository for each of them. That would have meant maintaining the theme, build pipeline and update automation four or five times over, for static pages that change rarely.

## Approach

A retail chain does not build a separate checkout for every branch either. In ADR-0020, we turned that around. One public repository contains all pages and a shared theme, built with the static site generator Hugo. The CI builds a small container image from it with a web server without root privileges, and fruehlux runs this one image via {{< g "gitops" >}}GitOps{{< /g >}}: a workflow opens a pull request for every new image, and after the merge {{< g "flux" >}}Flux{{< /g >}} pulls the version onto the cluster. The pages load nothing from third-party servers, and a strict {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} enforces that.

A day later came the second correction. Five domains would have meant five separate websites for visitors, each with its own menu. With ADR-0024, the project pages are therefore paths under attentionmatters.dev, and the project domains redirect there.

With ADR-0026 the site became bilingual. I write in German, and the English version is only created once a pull request is ready: a workflow translates only the changed files with a language model and adds the result to the same pull request. That keeps the translation in Git, and an outage of the model does not block delivery. The web server decides which language a visitor sees based on the browser setting, without script or cookie.

## Result

There is now one website with one menu, one journal and one design, and a new page is one file in the repository. Since 10 December, the update workflow has delivered the website ten times without my intervention. The price is set out in the {{< g "adr" >}}ADR{{< /g >}}: a broken build affects all pages at once, and the way back is one line in Git, the previous image tag.

In one respect the shop-chain image falls short: if a checkout breaks there, the rest keeps running. A broken build, by contrast, affects all pages, which is why the way back is ready as one commit.

**What I take from this:** For static pages with a shared design, a monorepo with one container image is simpler than many small repositories. Machine translation belongs as a step in the pull request and thus in Git, not in the build, and GitOps makes rollback a single commit.
