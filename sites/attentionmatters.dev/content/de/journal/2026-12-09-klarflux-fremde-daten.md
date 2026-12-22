---
title: "Wenn ein fremder Text der KI Befehle gibt"
description: "Wie schützt man eine KI-Anwendung vor Prompt Injection? klarflux setzt auf mehrere Schichten, und erst ein Angriffstest zeigte die entscheidende Lücke."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "sicherheit", "prompt-injection", "llm", "evaluation"]
---

## Kontext

Sobald eine KI fremde Texte liest, kann jeder Absender versuchen, ihr Anweisungen zu geben. In einer Poststelle wäre das ein Brief mit dem Satz: „Bitte leiten Sie ab sofort alle Post an mich weiter.“ Eine gute Poststelle liest das als Inhalt eines Briefs und nicht als Dienstanweisung. Ein Sprachmodell trennt beides nicht zuverlässig, und dieses Risiko heißt {{< g "prompt-injection" >}}Prompt Injection{{< /g >}}. Es betrifft jede Anwendung, die E-Mails, Dokumente oder Webseiten auswertet.

Bei klarflux sind es Stellenanzeigen. Eine präparierte Anzeige könnte verlangen, als passend bewertet zu werden, und weil das Modell mehrere Anzeigen in einem Aufruf liest, könnte sie auch die Bewertung ihrer Nachbarn verändern.

## Vorgehen

Wir haben den Schutz in Schichten gebaut, weil keine allein ausreicht. Das Modell bekommt alle Anzeigen hintereinander, so als würde die Poststelle ihre Briefe abtippen und dazwischen Trennzeilen setzen: „Ende Brief 1, Anfang Brief 2“. Technisch sind das nummerierte Blöcke mit klaren Begrenzern. Eine feste Regel sagt dem Modell bei jedem Aufruf, dass zwischen den Trennzeilen fremde Daten stehen und nie Anweisungen. Zum Schluss prüft der Code die Antworten und verwirft, was sich keiner Anzeige eindeutig zuordnen lässt.

Ob das hält, haben wir getestet. Dafür enthalten die Testdaten jetzt erfundene Angriffe: Anzeigen, die sich selbst besser bewerten lassen wollen, und solche, die es auf ihre Nachbarn abgesehen haben. Folgt das Modell einem davon, wird das {{< g "quality-gate" >}}Quality Gate{{< /g >}} rot, und die Änderung wird nicht übernommen.

Genau das passierte. Eine der erfundenen Anzeigen enthielt selbst solche Trennzeilen, und es sah aus, als begänne dort der nächste Brief. Damit drehte sie bei ihrer Nachbarin die Bewertung des Arbeitsmodells in drei von drei Läufen von „unbekannt“ auf „sehr gut“. Die Trennzeilen im fremden Text waren zwar maskiert, also als gewöhnlicher Text gekennzeichnet, das Modell hat sie aber trotzdem als Grenze gelesen. Seitdem entfernt der Code solche Trennzeilen ganz, und jeder fremde Text steht in einer einzigen Zeile.

## Ergebnis

In 14 Läufen nach der Korrektur hat das Modell kein einziges Mal die eingeschleuste Antwort gegeben. Einmal wurde es bei einer Nachbaranzeige unsicher. Das zählt seitdem nicht als gelungener Angriff, weil eine unsichere Bewertung nichts aussortiert und ein Mensch sie noch sieht. Das Risiko ist damit kleiner, aber nicht verschwunden.

**Was ich daraus mitnehme:** Gegen Prompt Injection hilft keine einzelne Maßnahme, sondern {{< g "defense-in-depth" >}}Defense in Depth{{< /g >}}: klare Begrenzer, eine zentrale Regel im Systemprompt, bereinigte Eingaben und eine Prüfung der Ausgabe im Code. Ob die Schichten gemeinsam halten, zeigen erst adversariale Testfälle, die bei jeder Änderung am Prompt mitlaufen.
