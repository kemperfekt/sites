---
title: "Vom Handwerker zum Architekten"
description: "Wie behält man die Kontrolle, wenn KI-Agenten die Software entwickeln? Mit Agentic Engineering, Guardrails und klaren Entscheidungen, am Beispiel fruehlux."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
---

## Kontext

Wer jeden Schritt freigibt, wird selbst zum Engpass. So haben wir in fruehlux bisher gearbeitet: Jeder Schritt wartete auf meine Zustimmung, und jeden Pull Request habe ich selbst gemergt. Zugegebenermaßen habe ich dabei auch Details freigegeben, die ich gar nicht beurteilen konnte. Das war keine echte Kontrolle, sondern ein Gefühl davon. Die Entscheidungen, die eine Plattform wirklich prägen, bekamen dagegen nicht mehr Aufmerksamkeit als eine geänderte Zeile. Wenn KI-Agenten den Code schreiben, muss Kontrolle also anders entstehen als durch Mitlesen.

## Vorgehen

Auf einer Baustelle prüft der Architekt auch nicht jeden Stein. Er zeichnet den Plan, legt die Anforderungen fest und beurteilt, ob das Gebäude ihnen entspricht. So arbeite ich ab jetzt mit Claude: Ich setze für jede Aufgabe Ziel und Rahmen, genehmige jede Architekturentscheidung, bevor gebaut wird, und beurteile, was dabei herauskommt. Dazwischen arbeitet der Agent selbstständig. Diese Arbeitsweise heißt Agentic Engineering.

Zum Rahmen gehören feste Leitplanken, im Fachjargon Guardrails. Jede Änderung muss durch die CI, also durch automatische Kontrollen und Sicherheitschecks, bevor sie übernommen wird. Auf mich warten nur noch neue Architekturentscheidungen, zusätzliche laufende Kosten und Eingriffe, bei denen Daten verloren gehen könnten. Weil niemand jedes Risiko vorher aufzählen kann, kommt eine Meldepflicht dazu: Erhöht eine Änderung das Betriebsrisiko, die Angriffsfläche oder den Wartungsaufwand spürbar oder lässt sie sich schwer zurücknehmen, muss der Agent das von sich aus sagen, und dann entscheide ich.

Auch ein guter Rahmen hat Lücken. Deshalb haben wir drei Dinge eingeplant, die sie sichtbar machen sollen: einen regelmäßigen Vergleich zwischen Code und tatsächlicher Infrastruktur (Drift-Erkennung), ein Monitoring mit mindestens einem Alarm und eine kurze Zusammenfassung pro Woche. Aus jeder gefundenen Lücke wird eine neue Prüfung.

## Ergebnis

Die neue Arbeitsweise ist beschlossen und steht mit ihren Nachteilen in [ADR-0013](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md). Ich sehe nicht mehr jede Änderung, bevor sie übernommen wird, und das Ergebnis hängt stärker davon ab, wie genau ich Ziel und Rahmen beschreibe.

Auch ein Architekt muss sein Gebäude erklären können. Deshalb will ich zu jedem Baustein vier Fragen beantworten können: Welches Problem löst er, warum er und nicht die Alternative, was sind seine Stärken und Schwächen, und was geht typischerweise schief?

**Was ich daraus mitnehme:** Entwickeln KI-Agenten die Software, verlagert sich die Kontrolle vom Code-Review zu den Guardrails: Architekturentscheidungen als {{< g "adr" >}}ADR{{< /g >}}, die CI als {{< g "quality-gate" >}}Quality Gate{{< /g >}} und eine Meldepflicht für Risiken. Wie gut das Ergebnis wird, hängt dann stärker von der Qualität der Vorgaben ab.
