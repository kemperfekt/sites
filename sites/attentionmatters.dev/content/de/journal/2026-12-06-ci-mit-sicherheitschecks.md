---
title: "Auch der Wachhund braucht einen Wachhund"
description: "Wie die CI von fruehlux mit Checkov und Trivy jede Änderung prüft, und warum die Prüfwerkzeuge selbst per Prüfsumme abgesichert sind (Supply Chain Security)."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy", "supply-chain"]
---

## Kontext

Ein Sicherheitsscanner sieht alles, und genau das macht ihn gefährlich. Story 3 von fruehlux war die erste, die ich als Architekt geführt habe: Ich habe Ziel und Rahmen gesetzt, die Agenten haben gebaut, und die CI hat geprüft. Ziel war, dass keine Änderung `main` erreicht, ohne eine Sicherheitsschleuse zu passieren.

## Vorgehen

Wir haben vier Prüfungen in die CI gelegt. {{< g "terraform" >}}Terraform{{< /g >}} prüft Format und Gültigkeit, Checkov prüft den Infrastruktur-Code gegen Sicherheitsregeln, und Trivy durchsucht das Repository nach Geheimnissen und bekannten Lücken. Dazu verhindert ein Lock im Terraform-State, dass zwei Läufe gleichzeitig die Infrastruktur ändern. Lokal und in GitHub läuft dasselbe Skript, und fehlt in der CI ein Werkzeug, bricht sie ab, statt die Prüfung still zu überspringen.

Checkov meldet auch Best Practices, die zu einer kleinen Plattform nicht passen. Sechs von 27 Prüfungen habe ich bewusst akzeptiert, etwa die Replikation des State-Buckets in eine zweite Region, weil die Versionierung schon gegen Verlust schützt und eine zweite Region für eine kleine Plattform mehr Betrieb als Nutzen bringt. Jede Ausnahme steht mit Begründung im Code, und ihre Zahl verfolge ich im Wochenbericht.

Die wichtigste Entscheidung betraf die Werkzeuge selbst. Im März 2026 wurde die offizielle GitHub-Action von Trivy gekapert und hat Zugangsdaten aus CI-Läufen gestohlen. Ein unterwanderter Scanner ist ein Generalschlüssel, deshalb laufen bei uns alle Prüfwerkzeuge in fester Version, und ihre Prüfsumme wird vor dem Start verglichen. Weicht sie ab, startet das Werkzeug nicht.

## Ergebnis

Den Schutz haben wir getestet: Ein absichtlich eingebauter AWS-Schlüssel wurde blockiert, bevor er `main` erreichen konnte. Zwei Situationen habe ich mir eingeprägt. Ist die CI morgens rot, obwohl niemand etwas geändert hat, wurde über Nacht eine Lücke in einer Abhängigkeit bekannt, und das ist gewollt. Meldet Terraform „state locked“, prüfe ich zuerst, ob wirklich kein anderer Lauf aktiv ist, und entsperre erst dann.

An einer Stelle hinkt das Bild vom Wachhund: Einen echten Hund prüft man, indem man ihm zusieht. Ein Prüfwerkzeug prüft man, bevor es überhaupt anfängt, über seine Version und seine Prüfsumme.

**Was ich daraus mitnehme:** Supply Chain Security gilt auch für die Sicherheitswerkzeuge in der CI: feste Versionen, Prüfsummen und Abbruch statt stillem Überspringen. Ausnahmen von Policy-as-Code-Regeln (Checkov) gehören mit Begründung neben die Ressource und in eine Kennzahl, damit aus einer Ausnahme keine Gewohnheit wird.
