---
title: "Ein Recruiter liest meine Bewerbung, bevor ich sie sehe"
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "agenten", "claude", "bewerbung"]
---

klarflux entwirft auch Anschreiben und Lebenslauf, und zwar als Skill in einer
Claude-Session. Jede Aussage muss sich dabei auf einen Eintrag in meinem
Erfahrungsinventar stützen. Trotzdem habe ich an jedem Entwurf noch ein bis zwei
Stunden nachgearbeitet, und weitere Regeln im Skill haben daran nicht viel geändert.
Deshalb arbeiten seit heute drei Agenten zusammen statt einem.

## Woran es lag

Zum einen hat der Skill das Anschreiben oft mit einer Geschichte aus meiner Laufbahn
begonnen, die schon über zehn Jahre alt war. Das wirkt so, als läge das Relevante in
der Vergangenheit. Zum anderen hat er die Anforderungen der Stelle erst ganz am Ende
geprüft, als ich die Entwürfe schon vor mir hatte.

## Drei Rollen

Der **Koordinator** ist die Session, mit der ich spreche. Er sammelt alles ein und
schreibt ein kurzes Briefing mit drei oder vier Kernanforderungen, also dem, was die
Rolle wirklich braucht, und nicht der ganzen Liste aus der Anzeige.

Der **Schreib-Agent** startet mit frischem Kontext und bekommt nur dieses Briefing. Die
Stellensuche, die Arbeitgeberprüfung und alles andere, was sich in der Session
angesammelt hat, sieht er nicht.

Der **Recruiter-Agent** hat beim Schreiben nicht zugeschaut und liest die Entwürfe so,
wie jemand, der viele Bewerbungen sichtet: Wie wirkt das in den ersten Sekunden, ist
jede Kernanforderung belegt, und stehen die jüngsten Stationen vorne?
([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0031-writer-agent-and-recruiter-review.md))

Was sich an den Formulierungen verbessern lässt, geht zurück an den Schreib-Agenten,
höchstens zweimal. Wenn ein Fakt fehlt, fragt mich der Koordinator, und zwar eine
Frage nach der anderen. Erst danach bekomme ich die Entwürfe zu sehen, und abschicken
tue ich sie natürlich selbst.

## Was ich daraus mitnehme

Ich finde es spannend, dass ein Agent mit weniger Kontext offenbar besser schreibt als
einer, der alles weiß. Ob die Nacharbeit dadurch wirklich weniger wird, ist im Moment
noch eine Hypothese, und deshalb messe ich das nach jeder Bewerbung.
