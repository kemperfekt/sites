---
title: "Das ganze Wissen auf einmal"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr"]
---

Die alte Version von WuffChat hat ihr Wissen aus einer Vektordatenbank geholt, also
passende Textstücke herausgesucht und nur die dem Modell gegeben. Das ist der übliche
Weg, im Fachjargon Retrieval-Augmented Generation oder kurz RAG, und trotzdem hat die Suche manchmal schlicht die falschen Einträge geliefert. Für
den Neubau wollte ich deshalb wissen, ob es auch einfacher geht.

## Ein Spike mit zwei Varianten

Statt lange zu diskutieren, haben wir einen Spike gemacht, also ein zeitlich begrenztes
Experiment, das nur eine Frage beantworten soll. Die Wissensbasis hat ungefähr 52.000 Tokens, und das passt heute bequem in den
Kontext eines Modells. Wir haben also zwei Varianten gegeneinander laufen lassen: In
der einen liest WuffChat bei jeder Antwort das ganze Wissen mit, in der anderen sieht
es nur ein Inhaltsverzeichnis und schlägt einzelne Einträge über ein Werkzeug nach.
Beide liefen zweimal auf 15 Szenarien aus dem Testset.

Die Qualität war gleich, jedenfalls im Rahmen dessen, was zwei Läufe aussagen können.
Die Variante mit dem ganzen Wissen hat aber im Mittel nach knapp zwei Sekunden
geantwortet, die andere erst nach fast vier, weil sie für jede Antwort ein oder zwei
zusätzliche Runden zum Nachschlagen braucht. Und in einem Lauf hat die
Nachschlage-Variante beim Leinenziehen sogar alle Kriterien verfehlt, das Modell muss
eben selbst die richtigen Einträge finden.

## Der Haken mit dem Cache

Überrascht hat mich, wie sehr die Kosten am Cache hängen. Solange ein Gespräch läuft,
rechnet OpenAI das mitgelesene Wissen zum günstigen Cache-Preis ab. Der Cache hält
aber nur ein paar Minuten, und bei wenig Betrieb beginnt deshalb fast jedes Gespräch
mit einem teuren ersten Aufruf von etwa vier Cent. Damit kann ich für eine Vorschau
gut leben, aber im Blick behalte ich es trotzdem.

## Was ich daraus mitnehme

Die einfachste Variante hat gewonnen, und WuffChat braucht keine Vektordatenbank mehr.
Festgehalten ist das als Architekturentscheidung
([ADR-009](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)).
Das fand ich schön, weil damit ein ganzes Stück Code wegfällt, den niemand warten
muss. In der Entscheidung steht aber auch, wann wir sie wieder anschauen, nämlich wenn das Wissen über 100.000
Tokens wächst.
