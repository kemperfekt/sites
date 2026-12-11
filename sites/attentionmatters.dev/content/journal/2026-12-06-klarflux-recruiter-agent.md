---
title: "Ein Recruiter liest meine Bewerbung, bevor ich sie sehe"
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "agenten", "claude", "bewerbung"]
---

klarflux entwirft auch Anschreiben und Lebenslauf, als Skill in einer Claude-Session.
Jeder Satz muss sich auf einen Eintrag in meinem Erfahrungsinventar stützen. Trotzdem
habe ich an jedem Entwurf ein bis zwei Stunden nachgearbeitet. Mehr Regeln im Skill
haben daran nichts geändert. Seit heute arbeiten drei Agenten statt einem.

## Drei Rollen

Ein **Koordinator** sammelt alles und schreibt ein kurzes Briefing mit drei oder vier
Kernanforderungen: was die Rolle wirklich braucht, nicht die ganze Liste der Anzeige.

Ein **Schreib-Agent** entwirft nur aus diesem Briefing, mit frischem Kontext. Er sieht
nicht die Stellensuche, die Arbeitgeberprüfung und das Bewerbungsformular, die sich
in der Session angesammelt haben.

Ein **Recruiter-Agent**, der das Schreiben nicht miterlebt hat, liest wie jemand, der
viele Bewerbungen sichtet: Wie wirkt sie in den ersten Sekunden? Ist jede
Kernanforderung belegt? Kommen die jüngsten Stationen zuerst?
([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0031-writer-agent-and-recruiter-review.md))

Formulierungen gehen zurück an den Schreib-Agenten, höchstens zweimal. Fehlt ein Fakt,
fragt mich der Koordinator, eine Frage nach der anderen. Erst danach sehe ich die
Entwürfe. Abschicken tue ich selbst.

## Was ich daraus mitnehme

Ein Agent, der alles weiß, schreibt schlechter als einer, der nur das Nötige weiß. Und
eine Prüfung wirkt am besten, bevor ich lese, nicht danach. Ob das die Nacharbeit
wirklich senkt, ist eine Hypothese. Ich messe sie nach jeder Bewerbung.
