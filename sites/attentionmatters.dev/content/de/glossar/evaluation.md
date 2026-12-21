---
title: "Evaluation"
description: "Was ist eine Evaluation bei Sprachmodellen? Eine wiederholbare Messung, ob ein KI-System die Aufgabe so löst, wie es soll."
match: ["Evaluation"]
---

Ein Sprachmodell antwortet nie zweimal gleich, deshalb reicht ein einzelner Test nicht. Eine Evaluation misst die Qualität eines KI-Systems wiederholbar: festgelegte Aufgaben, feste Kriterien und eine Auswertung, die sich über Läufe vergleichen lässt.

Das ist wie eine Weinprobe mit Bewertungsbogen. Wer nur einmal nippt, hat einen Eindruck. Wer mit festem Bogen mehrere Gläser verkostet, kann sagen, ob der neue Jahrgang besser ist.

Man unterscheidet die Offline-Evaluation auf einem {{< g "testset" >}}Testset{{< /g >}}, die vor jeder Änderung als {{< g "quality-gate" >}}Quality Gate{{< /g >}} läuft, und die Feld-Evaluation auf echten Daten, die zeigt, ob das System im Betrieb hält, was der Test verspricht.

An einer Stelle hinkt das Bild: Ein Weinkenner bewertet selbst. Bei uns bewertet oft ein zweites Sprachmodell, und ich prüfe seine Urteile in Stichproben.
