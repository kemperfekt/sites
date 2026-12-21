---
title: "Five websites become one"
description: "How five planned landing pages became a bilingual Hugo website, as one container was delivered via GitOps and translated via workflow."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
sourceHash: "7bf522eea52af265"
machineTranslated: true
---

## Context

Five websites that have almost everything in common are four too many. For the Attention Matters umbrella brand, there was a design system with logo, colours, typefaces and a page template, and several domains were to get a landing page with it: attentionmatters.dev and the projects klarflux, halokline, fruehlux and WuffChat. ADR-0018 planned a separate repository for each of them. That would have meant maintaining the theme, build pipeline and update automation four or five times, for static pages that rarely change.

## Approach

A retail chain does not build a separate checkout for every branch either. In ADR-0020, we turned that round. One public repository contains all pages and a shared theme, built with the static site generator Hugo. CI builds a small container image from this, with a web server running without root privileges, and fruehlux runs this one image via {{< g "gitops" >}}GitOps{{< /g >}}: a workflow opens a pull request for every new image, and after the merge {{< g "flux" >}}Flux{{< /g >}} pulls the version onto the cluster. The pages load nothing from third-party servers, and a strict {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} enforces that.

A day later came the second correction. Five domains would have meant five separate websites for visitors, with their own menus. With ADR-0024, the project pages are therefore paths under attentionmatters.dev, and the project domains redirect there.

With ADR-0026, the site became bilingual. I write in German, and the English version is only created once a pull request is finished: a workflow translates only the changed files with a language model and adds the result to the same pull request. That means the translation lives in Git, and a failure of the model does not block delivery. Which language a visitor sees is decided by the web server according to the browser setting, without script or cookie.

## Outcome

There is now one website with a menu, a journal and a design, and a new page is one file in the repository. Since 10 December, the update workflow has delivered the website ten times without any intervention from me. The cost is set out in the {{< g "adr" >}}ADR{{< /g >}}: a broken build affects all pages at once, and getting back is done with one line in Git, the previous image tag.

**What I take from this:** For static pages with a shared design, a monorepo with a container image is simpler than many small repositories. Machine translation belongs as a step in the pull request and thus in Git, not in the build, and GitOps makes rollback a single commit.
