---
title: "Ein Recruiter liest meine Bewerbung, bevor ich sie sehe"
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "agenten", "claude", "bewerbung"]
---

Seit einer Woche entwirft klarflux auch Anschreiben und Lebenslauf, als Skill in
einer Claude-Session. Jeder Satz muss sich auf einen Eintrag in meinem
Erfahrungsinventar stützen, eine Checkliste prüft das. Trotzdem habe ich an jedem
Entwurf ein bis zwei Stunden nachgearbeitet. Seit heute schreiben zwei Agenten statt
einer.

## Woran es lag

Zwei Dinge habe ich immer wieder umgebaut. Erstens der Einstieg: Der Skill begann mit
einer prägenden Szene aus meiner Laufbahn, und die passendste war oft über zehn Jahre
alt. Wer das liest, denkt: Das Relevante liegt in der Vergangenheit. Zweitens die
Relevanz: Die Geschichte gab die Gliederung vor, und die Anforderungen der Stelle
wurden danach eingepasst. Geprüft wurde das erst, als ich die Entwürfe schon vor mir
hatte.

## Drei Rollen

Die Session wird zum **Koordinator**. Sie sammelt alles und schreibt ein Briefing mit
drei oder vier Kernanforderungen: was die Rolle wirklich braucht, nicht die ganze
Liste. Ein **Schreib-Agent** entwirft aus diesem Briefing allein, mit frischem
Kontext. Ein **Recruiter-Agent**, der das Schreiben nicht gesehen hat, liest wie
jemand, der viele Bewerbungen sichtet: erster Eindruck in Sekunden, jede
Kernanforderung abgedeckt, jede Aussage belegt
([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0031-writer-agent-and-recruiter-review.md)).

Formulierungen gehen zurück an den Schreib-Agenten, höchstens zwei Runden. Fehlt ein
Fakt oder eine Entscheidung, fragt mich der Koordinator, eine Frage nach der anderen.
Erst dann sehe ich die Entwürfe. Abschicken tue ich selbst.

## Was ich daraus mitnehme

Mehr Regeln im Skill haben meine Nacharbeit nicht verringert. Ein frischer Blick von
außen soll es tun. Ob das stimmt, ist Hypothese H14: Ich messe die Nacharbeit nach
jeder Bewerbung.
