---
title: "Mock"
description: "Was ist ein Mock in Tests? Ein nachgebauter Dienst, der in Tests feste Antworten liefert, statt den echten Dienst aufzurufen."
match: ["Mock", "Mocks"]
---

Ein Mock ersetzt in einem Test einen echten Dienst durch eine Attrappe, die feste Antworten liefert. So laufen Tests schnell, ohne Netz und ohne Kosten, und sie prüfen genau die eigene Logik.

Ein Mock ist wie ein Flugsimulator. Piloten trainieren darin jede Situation gefahrlos, aber der Simulator kann nur, was seine Entwickler über das echte Flugzeug wussten. Kennt der Simulator eine Eigenheit nicht, lernt der Pilot sie erst in der Luft.

Genau da liegt die Grenze: Ein Mock bildet ab, was wir über eine Schnittstelle zu wissen glauben, nicht wie sie sich wirklich verhält. Details wie ein Header, den der echte Dienst anders erwartet, zeigt erst ein Integrationstest oder der erste echte Lauf.

An einer Stelle hinkt das Bild: Ein Fehler im Simulator kostet nichts. Im Betrieb braucht es deshalb sichere Voreinstellungen, damit ein unbekannter Fehler keinen Schaden anrichtet.
