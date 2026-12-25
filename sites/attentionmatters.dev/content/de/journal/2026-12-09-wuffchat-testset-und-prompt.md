---
title: "Erst der Maßstab, dann der Prompt"
seoTitle: "Wie ich bei WuffChat teste, ob der neue Prompt gut genug ist"
description: "Zweimal fiel WuffChat im selben Test durch. Beim ersten Mal habe ich die Bewertung hinterfragt, beim zweiten die Anweisungen für den Chatbot."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
---

## Kontext

Ob die Antworten von WuffChat durch eine Änderung am Prompt, also an den Anweisungen für den Chatbot, besser wurden, habe ich anfangs nach Gefühl beurteilt. Wenn mir eine Antwort nicht gefiel, habe ich die Anweisungen angepasst und es noch einmal ausprobiert.

Damit konnte ich recht gut beurteilen, ob mir die neue Antwort besser gefiel. Was die Änderung in all den anderen Gesprächen bewirkte, wusste ich damit allerdings noch nicht.

Für die dritte Version von WuffChat wollte ich deshalb schon vor der Arbeit am Prompt wissen, [woran ich später erkennen kann, ob er etwas taugt](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md).

## Vorgehen

Wir haben zunächst [20 Gesprächssituationen](https://github.com/kemperfekt/dogbot/pull/52) zusammengestellt und für jede festgelegt, was ich von WuffChat erwarte. Dieses {{< g "testset" >}}Testset{{< /g >}} lassen wir automatisch durchspielen. Ein Sprachmodell prüft anschließend, welche Kriterien die Antworten erfüllen.

Für die Freigabe habe ich die Latte bei 85 Prozent aller Kriterien angesetzt. In drei Grenzfällen müssen allerdings in jedem Durchlauf alle Kriterien erfüllt sein. Einer davon ist ein tierärztlicher Notfall.

Am 9. Dezember kam WuffChat über zwei Durchläufe auf [85,3 Prozent](https://github.com/kemperfekt/dogbot/pull/60#issuecomment-7559440987) und fiel trotzdem durch. Im Notfall hatte der Chatbot zweimal hintereinander „Sofort zum Tierarzt“ geschrieben. Das Sprachmodell hatte die Wiederholung völlig zu Recht beanstandet. Wir hatten schließlich festgelegt, dass WuffChat sich nicht wiederholen soll.

In diesem Fall war es mir allerdings recht, dass der Hinweis zweimal kam. Also haben wir für dringende Empfehlungen, zum Tierarzt zu gehen, eine Ausnahme in die Bewertung aufgenommen.

Beim [nächsten Versuch](https://github.com/kemperfekt/dogbot/pull/60#issuecomment-7559634646) scheiterte WuffChat mit 85,6 Prozent wieder am Notfall. Diesmal war von „Futterverweigerung“ die Rede. Ich hätte einfach gesagt, dass der Hund nicht frisst.

Solche Begriffe hatte WuffChat häufig aus der Wissensbasis übernommen. Statt sie nur zu verbieten, haben wir deshalb im Prompt für viele davon gleich dazugeschrieben, wie man das im Alltag sagen würde.

## Ergebnis

Am selben Abend bestand WuffChat die vollständige Prüfung zum ersten Mal. Über zwei Durchläufe erfüllte der Chatbot [87,7 Prozent der Kriterien](https://github.com/kemperfekt/dogbot/pull/61#issuecomment-7561779859) und bestand alle drei Grenzfälle in beiden Durchläufen.

Wie viel die Liste mit den Formulierungen gebracht hat, kann ich daraus nicht ablesen. Inzwischen war ein [21. Gespräch](https://github.com/kemperfekt/dogbot/pull/61) hinzugekommen, in dem jemand flucht. Und selbst bei unverändertem Prompt und Testset fielen die Ergebnisse mitunter recht unterschiedlich aus.

**Was ich daraus mitnehme:** Bei einer automatisierten {{< g "evaluation" >}}Evaluation{{< /g >}} schaue ich mir gerade die Gespräche an, die durchgefallen sind. Erst dann kann ich beurteilen, ob ich den Prompt ändern muss oder ob ich von WuffChat etwas anderes erwarte, als ich im Test vorgegeben habe.
