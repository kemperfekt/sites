---
title: "Fahrzeit statt Ortsliste"
description: "Wie klarflux 1.0.0-rc.2 Stellen nach der Autofahrzeit vom Wohnort filtert, mit openrouteservice, und warum der erste echte Lauf an einem Accept-Header scheiterte."
date: 2026-12-13
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "geocoding", "routing", "jobsuche"]
---

## Kontext

Eine Liste aller Orte, in denen ich arbeiten würde, wird nie fertig. klarflux sortiert Stellen aus, die regelmäßige Präsenz an einem Ort verlangen, der nicht zu meiner Region gehört, und bisher war diese Region eine Ortsliste, die ich von Hand gepflegt habe. Am 12. Dezember fiel deshalb eine passende Stelle heraus, rund eine Stunde Fahrt entfernt, nur weil ihr Ort auf der Liste fehlte.

## Vorgehen

Statt Orte aufzuzählen, lege ich jetzt eine maximale Fahrzeit mit dem Auto fest. Luftlinie hätte ohne API-Key funktioniert, unterschätzt aber Täler und Bergstraßen, deshalb habe ich mich für die Fahrzeit entschieden. Wir haben dafür die gehostete API von openrouteservice angebunden: Geocoding macht aus einem Ortsnamen Koordinaten, Routing berechnet die Fahrzeit. Die Entscheidung für den externen Dienst steht in einem {{< g "adr" >}}ADR{{< /g >}}, weil damit ein neuer Schlüssel und eine neue Abhängigkeit dazukommen.

Die Abfragen laufen in einem eigenen Schritt, und das Ergebnis jedes Orts landet in einer Tabelle. Die eigentliche Prüfung liest nur diese Tabelle und ruft nie das Netz auf, damit sie deterministisch bleibt. Jeder Ort wird nur einmal abgefragt, höchstens 100 neue pro Lauf, und Orte, die schon in Luftlinie zu weit weg sind, bekommen gar keine Route. Ein Ort, den klarflux noch nicht kennt, gilt als unklar und schließt nie aus.

Der erste echte Lauf hat 100 Orte nachgeschlagen und keinen einzigen geroutet. Getestet hatten wir nur mit nachgebauten Antworten ({{< g "mock" >}}Mocks{{< /g >}}), denn aus der Entwicklungsumgebung war der Dienst nicht erreichbar. Ein Mock ist wie ein Flugsimulator: Er trainiert genau das, was seine Entwickler über das echte Flugzeug wussten. Die Ursache war ein Header: Das Routing antwortet in GeoJSON (`application/geo+json`), unser Client verlangte per `Accept` aber nur `application/json`, und diese Kombination lehnt der Dienst ab. Seit der Client beide Formate akzeptiert, hat der nächste Lauf 57 Strecken berechnet, und nach dem täglichen Lauf am 13. Dezember war kein Ort mehr offen.

## Ergebnis

Ich pflege keine Ortsliste mehr, und Stellen in der Nähe fallen nicht mehr heraus, weil ein Dorf fehlt. Weil Unbekanntes nie ausschließt, hat der fehlgeschlagene erste Lauf auch keine Stelle gekostet: Die Orte blieben einfach unklar, bis der nächste Lauf sie nachholte. Nach dem ersten Lauf reichen ein paar Dutzend Abfragen am Tag.

Mit der Fahrzeit ist am 13. Dezember die Version `1.0.0-rc.2` erschienen, der zweite {{< g "release-candidate" >}}Release Candidate{{< /g >}}. Er bündelt außerdem die beiden Fehlerbehebungen aus dem [Beitrag zu rc.1](/de/journal/2026-12-12-klarflux-release-candidate/): Stellen aus E-Mail-Alerts bekommen ihren Text von der Jobbörse des Arbeitgebers, und abgeschnittene KI-Antworten kosten keine ganzen Stapel mehr. Der tägliche Lauf danach hat alle offenen Bewertungen nachgeholt, ohne eine einzige abgeschnittene Antwort.

An einer Stelle hinkt das Bild vom Flugsimulator: Ein Fehler im Simulator kostet nichts. Hier hätte er Stellen kosten können, wenn Unbekanntes nicht grundsätzlich als unklar gälte.

**Was ich daraus mitnehme:** Mocks testen nur, was wir über eine API zu wissen glauben, und Content Negotiation über den `Accept`-Header gehört genau zu den Details, die erst ein Integrationstest gegen den echten Dienst zeigt. Wenn der nicht möglich ist, braucht der erste Lauf eine geplante Prüfung anhand von Zählern im Log und einen Fail-safe-Default, bei dem ein Fehler nichts aussortiert.
