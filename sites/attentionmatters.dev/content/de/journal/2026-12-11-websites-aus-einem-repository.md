---
title: "Alle Websites aus einem Repository"
date: 2026-12-11
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
---

Innerhalb von zwei Tagen sind aus fünf geplanten Einzel-Websites eine einzige
geworden: attentionmatters.dev mit den Projektseiten, dem Journal und zwei Sprachen,
gebaut in einem Repository und als ein Container auf meinem Cluster ausgeliefert.

## Kontext

Für die Dachmarke Attention Matters gab es inzwischen ein Design-System, also ein Logo,
Farben, Schriften und eine Vorlage für Seiten. Mehrere Domains sollten damit eine
Landingpage bekommen: attentionmatters.dev, die Projekte klarflux, halokline,
fruehlux und WuffChat. Die ursprüngliche Planung in ADR-0018 sah dafür je ein eigenes
Repository vor. Das hätte aber bedeutet, das Theme, die Build-Pipeline und die
Update-Automatik vier- oder fünfmal zu pflegen, für statische Seiten, die sich selten
ändern und fast alles gemeinsam haben.

## Vorgehen

In ADR-0020 haben wir das umgedreht: Ein öffentliches Repository enthält alle Seiten
und ein gemeinsames Theme aus dem Design-System, gebaut mit Hugo, einem Generator für
statische Websites. Die CI baut daraus ein einziges kleines Container-Image mit einem
Webserver ohne Root-Rechte, und fruehlux betreibt dieses eine Image. Ein Workflow
prüft regelmäßig, ob es ein neues Image gibt, und legt dann selbst einen Pull Request
an, der nach grünen Checks gemergt wird. Danach holt Flux die neue Version auf den
Cluster. Das ist GitOps: Was auf dem Cluster läuft, steht in Git, und ich fasse den
Cluster selbst nicht an. Die Seiten laden nichts von fremden Servern, keine Schriften,
keine Skripte, keine Analyse, und eine strenge Content-Security-Policy erzwingt das.

Einen Tag später kam die zweite Korrektur. Jede Projektseite unter ihrer eigenen Domain
hätte für Besucher fünf getrennte Websites bedeutet, jede mit eigenem Menü, und für das
Journal oder das Impressum hätte man immer zurückspringen müssen. Mit ADR-0024 sind die
Projektseiten deshalb Pfade unter attentionmatters.dev geworden, und die
Projektdomains leiten dauerhaft dorthin um, bis ein Projekt einmal ein eigenes Produkt
unter seiner Domain hat.

Mit ADR-0026 wurde die Seite zweisprachig. Ich schreibe auf Deutsch, und die englische
Fassung entsteht erst, wenn ein Pull Request fertig ist: Ein Workflow übersetzt dann nur
die geänderten Dateien mit einem Sprachmodell und legt das Ergebnis im selben Pull
Request ab, wo ich es noch korrigieren könnte. So landet die Übersetzung in Git und
nicht erst beim Bauen, und ein Ausfall des Modells kann keine Auslieferung blockieren.
Welche Sprache ein Besucher sieht, entscheidet der Webserver anhand der
Spracheinstellung des Browsers, ganz ohne Skript und Cookie. Impressum und
Datenschutz werden bewusst nicht maschinell übersetzt.

## Ergebnis

Es gibt jetzt eine Website mit einem Menü, einem Journal und einem Design, und eine neue
Seite ist eine Datei im Repository. Seit dem 10. Dezember hat der Update-Workflow die
Website zehnmal ohne mein Zutun ausgeliefert. Der Preis dieser Lösung steht auch in der
ADR: Ein kaputter Build oder ein fehlerhaftes Release trifft alle Seiten auf einmal.
Zurück geht es dann mit einer Zeile in Git, nämlich dem vorherigen Image-Tag.
