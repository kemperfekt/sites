---
title: "From five websites to one"
description: "How five planned landing pages became a bilingual Hugo website, when a container was delivered by GitOps and translated through a workflow."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
sourceHash: "4f881cacd7d5d92a"
machineTranslated: true
---

## Context

Five websites that share almost everything are four too many. For the Attention Matters umbrella brand, there was a design system with a logo, colours, fonts and a page template, and several domains were meant to get a landing page with it: attentionmatters.dev and the projects klarflux, halokline, fruehlux and WuffChat. ADR-0018 planned a separate repository for each of them. That would have meant maintaining the theme, build pipeline and update automation four or five times, for static pages that rarely change.

## Approach

In ADR-0020, we turned that around. One public repository contains all pages and a shared theme, built with the static site generator Hugo. The CI builds a small container image from it with a web server without root privileges, and fruehlux runs this one image through GitOps: a workflow opens a pull request for each new image, and after the merge Flux pulls the version onto the cluster. The pages load nothing from external servers, and a strict Content Security Policy enforces that.

One day later came the second correction. Five domains would have meant five separate websites for visitors, each with its own menu. With ADR-0024, the project pages are therefore paths under attentionmatters.dev, and the project domains redirect there.

With ADR-0026, the site became bilingual. I write in German, and the English version is only created once a pull request is ready: a workflow translates only the changed files with a language model and adds the result to the same pull request. That way, the translation lives in Git, and a model outage does not block delivery. The web server decides which language a visitor sees based on the browser setting, without script or cookie.

## Result

There is now one website with one menu, one journal and one design, and a new page is just a file in the repository. Since 10 December, the update workflow has delivered the website ten times without my intervention. The price is noted in the ADR: a broken build affects all pages at once, and going back is done with one line in Git, the previous image tag.

**What I take from this:** for static pages with a shared design, a monorepo with one container image is simpler than many small repositories. Machine translation belongs as a step in the pull request and therefore in Git, not in the build, and GitOps makes the rollback a single commit.
