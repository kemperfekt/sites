---
title: "All websites from one repository"
date: 2026-12-11
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
sourceHash: "88ab54f349dd9665"
machineTranslated: true
---

Within two days, five planned individual websites became one: attentionmatters.dev with the project pages, the journal and two languages, built in one repository and delivered as a single container on my cluster.

## Context

By then, there was already a design system for the Attention Matters brand: a logo, colours, typefaces and a page template. Several domains were meant to get a landing page with it: attentionmatters.dev, the projects klarflux, halokline,
fruehlux and WuffChat. The original plan in ADR-0018 called for a separate repository for each of them. But that would have meant maintaining the theme, the build pipeline and the update automation four or five times, for static pages that change rarely and share almost everything.

## Approach

In ADR-0020, we turned that around: one public repository contains all pages and a shared theme from the design system, built with Hugo, a generator for static websites. CI builds a single small container image from this, with a web server without root privileges, and fruehlux runs this one image. A workflow regularly checks whether there is a new image, and then creates a pull request itself, which is merged after green checks. After that, Flux pulls the new version onto the cluster. That is GitOps: what runs on the cluster is in Git, and I do not touch the cluster itself. The pages do not load anything from third-party servers, no fonts, no scripts, no analytics, and a strict Content Security Policy enforces that.

One day later came the second correction. If each project page had its own domain, visitors would have seen five separate websites, each with its own menu, and for the journal or the imprint they would always have had to jump back first. With ADR-0024, the project pages therefore became paths under attentionmatters.dev, and the project domains now redirect there permanently, until a project one day has its own product under its domain.

With ADR-0026, the site became bilingual. I write in German, and the English version is only created when a pull request is ready: a workflow then translates only the changed files with a language model and places the result in the same pull request, where I could still correct it. That way, the translation lands in Git and not only during the build, and an outage of the model cannot block a deployment. Which language a visitor sees is decided by the web server based on the browser language setting, completely without script and cookie. Imprint and privacy policy are deliberately not translated automatically.

## Result

There is now one website with a menu, a journal and a design, and a new page is one file in the repository. Since 10 December, the update workflow has delivered the website ten times without any action from me. The price of this solution is also written down in the ADR: a broken build or a faulty release affects all pages at once. Rolling back then takes one line in Git, namely the previous image tag.
