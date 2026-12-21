---
title: "Aus fünf Websites wird eine"
description: "Wie aus fünf geplanten Landingpages eine zweisprachige Hugo-Website wurde, als ein Container per GitOps ausgeliefert und per Workflow übersetzt."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
---

## Kontext

Fünf Websites, die fast alles gemeinsam haben, sind vier zu viel. Für die Dachmarke Attention Matters gab es ein Design-System mit Logo, Farben, Schriften und einer Seitenvorlage, und mehrere Domains sollten damit eine Landingpage bekommen: attentionmatters.dev und die Projekte klarflux, halokline, fruehlux und WuffChat. ADR-0018 sah dafür je ein eigenes Repository vor. Das hätte bedeutet, Theme, Build-Pipeline und Update-Automatik vier- oder fünfmal zu pflegen, für statische Seiten, die sich selten ändern.

## Vorgehen

Eine Ladenkette baut auch nicht für jede Filiale eine eigene Kasse. In ADR-0020 haben wir das umgedreht. Ein öffentliches Repository enthält alle Seiten und ein gemeinsames Theme, gebaut mit dem Static Site Generator Hugo. Die CI baut daraus ein kleines Container-Image mit einem Webserver ohne Root-Rechte, und fruehlux betreibt dieses eine Image per {{< g "gitops" >}}GitOps{{< /g >}}: Ein Workflow öffnet für jedes neue Image einen Pull Request, und nach dem Merge holt {{< g "flux" >}}Flux{{< /g >}} die Version auf den Cluster. Die Seiten laden nichts von fremden Servern, und eine strenge {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} erzwingt das.

Einen Tag später folgte die zweite Korrektur. Fünf Domains hätten für Besucher fünf getrennte Websites mit eigenem Menü bedeutet. Mit ADR-0024 sind die Projektseiten deshalb Pfade unter attentionmatters.dev, und die Projektdomains leiten dorthin um.

Mit ADR-0026 wurde die Seite zweisprachig. Ich schreibe auf Deutsch, und die englische Fassung entsteht erst, wenn ein Pull Request fertig ist: Ein Workflow übersetzt nur die geänderten Dateien mit einem Sprachmodell und legt das Ergebnis im selben Pull Request ab. So liegt die Übersetzung in Git, und ein Ausfall des Modells blockiert keine Auslieferung. Welche Sprache ein Besucher sieht, entscheidet der Webserver anhand der Browsereinstellung, ohne Skript und Cookie.

## Ergebnis

Es gibt jetzt eine Website mit einem Menü, einem Journal und einem Design, und eine neue Seite ist eine Datei im Repository. Seit dem 10. Dezember hat der Update-Workflow die Website zehnmal ohne mein Zutun ausgeliefert. Der Preis steht im {{< g "adr" >}}ADR{{< /g >}}: Ein kaputter Build trifft alle Seiten auf einmal, und zurück geht es mit einer Zeile in Git, dem vorherigen Image-Tag.

An einer Stelle hinkt das Bild von der Ladenkette: Fällt dort eine Kasse aus, läuft der Rest weiter. Ein kaputter Build trifft dagegen alle Seiten, deshalb liegt der Rückweg als ein Commit bereit.

**Was ich daraus mitnehme:** Für statische Seiten mit gemeinsamem Design ist ein Monorepo mit einem Container-Image einfacher als viele kleine Repositories. Maschinelle Übersetzung gehört als Schritt in den Pull Request und damit in Git, nicht in den Build, und GitOps macht den Rollback zu einem einzigen Commit.
