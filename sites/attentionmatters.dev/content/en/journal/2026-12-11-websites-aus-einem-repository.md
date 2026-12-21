---
title: "From five websites to one"
description: "How five planned landing pages became a bilingual Hugo website, with a container delivered via GitOps and translated through a workflow."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
sourceHash: "8074a0df986e2374"
machineTranslated: true
---

## Context

Five websites that have almost everything in common are four too many. For the Attention Matters umbrella brand, there was a design system with logo, colours, typefaces and a page template, and several domains were meant to get a landing page with it: attentionmatters.dev and the projects klarflux, halokline, fruehlux and WuffChat. ADR-0018 provided for a separate repository for each of them. That would have meant maintaining the theme, build pipeline and update automation four or five times, for static pages that change rarely.

## Approach

A retail chain would not build a separate till for every branch either. In ADR-0020 we turned that around. One public repository contains all pages and a shared theme, built with the static site generator Hugo. CI builds a small container image from this, with a web server running without root privileges, and fruehlux runs this one image via GitOps: a workflow opens a pull request for each new image, and after the merge Flux pulls the version onto the cluster. The pages load nothing from third-party servers, and a strict Content Security Policy enforces that.

A day later came the second correction. Five domains would have meant five separate websites for visitors, each with its own menu. With ADR-0024, the project pages are therefore paths under attentionmatters.dev, and the project domains redirect there.

With ADR-0026, the site became bilingual. I write in German, and the English version is only created once a pull request is ready: a workflow translates only the changed files with a language model and stores the result in the same pull request. This keeps the translation in Git, and a failure of the model does not block delivery. Which language a visitor sees is decided by the web server based on the browser setting, without script or cookie.

## Result

There is now one website with one menu, one journal and one design, and a new page is just a file in the repository. Since 10 December, the update workflow has delivered the website ten times without my intervention. The price is in the ADR: a broken build affects all pages at once, and the way back is a single line in Git, the previous image tag.

In one respect, the retail-chain image falls short: if one till fails there, the rest keep running. A broken build, by contrast, affects all pages, which is why the way back is ready as one commit.

**What I take from this:** for static pages with a shared design, a monorepo with a container image is simpler than many small repositories. Machine translation belongs as a step in the pull request and thus in Git, not in the build, and GitOps makes rollback a single commit.
