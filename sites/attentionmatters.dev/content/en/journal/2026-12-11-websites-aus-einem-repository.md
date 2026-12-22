---
title: "From five websites to one"
description: "How five planned landing pages became a bilingual Hugo website, delivered as a container with GitOps and translated by workflow."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
sourceHash: "d43c5c1ede8b4591"
machineTranslated: true
---

## Context

Five websites that share almost everything are four too many. For the Attention Matters umbrella brand, there was a design system with a logo, colours, fonts and a page template, and several domains were meant to get a landing page with it: attentionmatters.dev and the projects klarflux, halokline, fruehlux and WuffChat. ADR-0018 split them across several repositories. That would have meant maintaining the theme, build pipeline and update automation three to five times for static pages that change rarely.

## Approach

A chain store does not build a separate till for every branch either. In ADR-0020, we turned that around. One public repository contains all the pages and a shared theme, built with the static site generator Hugo. CI builds a small container image from it with a web server without root privileges, and fruehlux runs this one image with {{< g "gitops" >}}GitOps{{< /g >}}: a workflow opens a pull request for every new image, and after the merge {{< g "flux" >}}Flux{{< /g >}} pulls the version onto the cluster. The pages load nothing from third-party servers, and a strict {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} enforces that.

A day later came the second correction. Five domains would have meant five separate websites for visitors, each with its own menu. With ADR-0024, the project pages are therefore paths under attentionmatters.dev, and the project domains redirect there.

With ADR-0026, the site became bilingual. The source is the German version, and the English version is only created once a pull request is ready: a workflow translates only the changed files with a language model and adds the result to the same pull request. That means the translation lives in Git, and if the model fails, only the new post has to wait, not the live website. Which language a visitor sees is decided by the web server based on the browser setting, without script or cookie.

## Result

There is now one website with one menu, one journal and one design, and a new page is one file in the repository. New versions are delivered by the update workflow without me doing anything. The price is in the {{< g "adr" >}}ADR{{< /g >}}: a broken build affects all pages at once, and the way back is a single line in Git, the previous image tag.

**What I take from this:** For static pages with a shared design, a monorepo with one container image is simpler than many small repositories. Machine translation belongs as a step in the pull request and therefore in Git, not in the build, and GitOps makes rollback a single commit.
