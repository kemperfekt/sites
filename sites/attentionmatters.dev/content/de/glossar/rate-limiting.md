---
title: "Rate Limiting"
description: "Was ist Rate Limiting? Eine Begrenzung, wie viele Anfragen ein Nutzer oder eine Adresse in einem Zeitraum stellen darf."
match: ["Rate Limiting"]
---

Rate Limiting begrenzt, wie oft jemand eine Schnittstelle in einem Zeitraum aufrufen darf, etwa zehn Nachrichten pro Minute. Es schützt vor Überlastung, vor Missbrauch und bei KI-Anwendungen vor allem vor unkontrollierten Kosten, weil jede Anfrage ein Sprachmodell aufruft.

Ein Freibad macht das mit dem Drehkreuz: Es lässt Menschen nur im Takt hinein, und wer zu schnell nachdrängt, wartet draußen.

Typisch sind mehrere Grenzen nebeneinander, pro Minute, pro Stunde und pro Tag, gezählt nach Sitzung oder Adresse. Ein hartes Tagesbudget darunter fängt ab, was durch die Zählung rutscht.
