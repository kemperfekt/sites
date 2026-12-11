---
title: "Zwei Paar Augen sehen mehr als eins"
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "bewerbung"]
---

klarflux hilft mir auch beim Schreiben von Anschreiben und Lebenslauf, und zwar mit
einem Skill, den ich in einer Claude-Session aufrufe. Jede Aussage muss sich dabei auf
einen Eintrag in meinem Erfahrungsinventar stützen. Trotzdem habe ich an jedem Entwurf
noch ein bis zwei Stunden nachgearbeitet, und weitere Regeln im Skill haben daran nicht
viel geändert.

## Woran es lag

Zum einen hat der Skill das Anschreiben oft mit einer Geschichte aus meiner Laufbahn
begonnen, die schon über zehn Jahre alt war. Das wirkt so, als läge das Relevante in
der Vergangenheit. Zum anderen hat er erst ganz am Ende geprüft, ob die Unterlagen
wirklich zu den Anforderungen der Stelle passen, also zu einem Zeitpunkt, an dem ich
die Entwürfe schon vor mir hatte.

## Zwei Rollen in einem Skill

Seit heute gibt es im Skill deshalb zwei getrennte Rollen, jede mit einer eigenen
Beschreibung
([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0031-writer-agent-and-recruiter-review.md)).
Die Session, mit der ich spreche, sammelt zuerst alles ein und schreibt ein kurzes
Briefing mit drei oder vier Kernanforderungen, also dem, was die Rolle wirklich
braucht, und nicht der ganzen Liste aus der Anzeige.

Die erste Rolle **erstellt** die Unterlagen, und zwar nur aus diesem Briefing. Die
zweite Rolle **prüft sie auf Passung**, ungefähr so, wie es jemand tut, der viele
Bewerbungen sichtet: Wie wirkt das in den ersten Sekunden, ist jede Kernanforderung
belegt, und stehen die jüngsten Stationen vorne? Beide Rollen starten mit frischem
Kontext, damit die Prüfung nicht schon weiß, was sich die Erstellung dabei gedacht hat.

Was sich an den Formulierungen verbessern lässt, geht zurück an die Erstellung,
höchstens zweimal. Wenn ein Fakt fehlt, fragt mich die Session, eine Frage nach der
anderen. Erst dann bekomme ich die Entwürfe zu sehen, und danach schaue ich sie mir
natürlich selbst noch einmal genau an, bevor ich irgendetwas abschicke.

## Was ich daraus mitnehme

Zwei Paar Augen sehen mehr als eins, und streng genommen sind es mit meinen sogar
drei. Ob die Nacharbeit dadurch wirklich weniger wird, ist im Moment noch eine
Hypothese, und deshalb messe ich das nach jeder Bewerbung.
