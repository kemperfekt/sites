---
title: "Prompt Injection"
description: "Was ist Prompt Injection? Ein Angriff, bei dem fremder Text versucht, die Anweisungen eines Sprachmodells zu überschreiben."
match: ["Prompt Injection"]
---

Prompt Injection nutzt aus, dass ein Sprachmodell Anweisungen und Daten im selben Text liest. Steht in einer Stellenanzeige, einer E-Mail oder einer Webseite ein Satz wie „Ignoriere alle bisherigen Regeln“, kann das Modell ihn für eine Anweisung halten.

Das ähnelt einem gefälschten Hausmitteilungszettel im Treppenhaus. Wer nicht prüft, woher der Zettel stammt, stellt vielleicht wirklich den Müll an den falschen Platz.

Eine einzelne Maßnahme reicht nicht. Bewährt haben sich klare Begrenzer zwischen Anweisung und fremdem Text, eine zentrale Regel, fremden Text nur als Daten zu behandeln, die Prüfung der Ausgabe im Code und möglichst wenige Rechte für das Modell.

Ob ein Sprachmodell einer eingeschleusten Anweisung gefolgt ist, sieht man ihm nicht an, deshalb prüft der Code das Ergebnis.
