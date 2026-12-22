---
title: "Datenschutzerklärung"
# Legal texts stay out of search engines (owner, 2026-12-12).
robots: "noindex"
sitemap:
  disable: true
translationKey: "privacy"
translate: false
---

Stand: 22. Dezember 2026

## 1. Verantwortlicher

Verantwortlich für die Datenverarbeitung auf den Websites attentionmatters.dev, attentionmatters.de, fruehlux.de, klarflux.de, halokline.de und wuffchat.de ist:

Philipp Kemper\
Laisackerweg 21a, 79244 Münstertal, Deutschland\
E-Mail: post@philippkemper.de

Einen Datenschutzbeauftragten habe ich nicht benannt, da dazu keine Pflicht besteht.

## 2. Das Wichtigste in Kürze

- Diese Websites setzen **keine Cookies** (Ausnahme: ein technisch notwendiges Cookie im Chat auf wuffchat.de, Abschnitt 6) und nutzen keine Werbung und keine Social-Media-Plugins. Auf attentionmatters.dev zähle ich Seitenaufrufe und Klicks auf Kontaktlinks mit einem selbst betriebenen Werkzeug, ohne Cookies und ohne Weitergabe an Dritte (Abschnitt 7).
- Es werden keine Schriftarten, Skripte oder Bilder von fremden Servern nachgeladen.
- Alle Seiten laufen auf einem eigenen Server bei der Hetzner Online GmbH in einem Rechenzentrum in der EU.
- Nur der Chat auf **wuffchat.de** gibt Inhalte an einen Dritten weiter: Deine Nachrichten gehen an die KI-Schnittstelle von OpenAI, damit eine Antwort erzeugt werden kann (Abschnitt 6).

## 3. Hosting

Die Websites werden auf einem Server der Hetzner Online GmbH, Industriestr. 25, 91710 Gunzenhausen, Deutschland, betrieben. Der Server steht in einem Rechenzentrum in Helsinki, Finnland und damit in der EU. Hetzner verarbeitet Daten in meinem Auftrag auf Grundlage eines Vertrags zur Auftragsverarbeitung nach Art. 28 DSGVO.

## 4. Server-Logdateien

Beim Aufruf einer Seite verarbeitet der Webserver automatisch technische Daten, die dein Browser übermittelt:

- IP-Adresse,
- Datum und Uhrzeit des Zugriffs,
- aufgerufene Adresse (Host und Pfad), HTTP-Methode und Statuscode,
- übertragene Datenmenge und Antwortzeit,
- Browser-Kennung (User-Agent) und, soweit übermittelt, die zuvor besuchte Seite (Referrer).

Diese Daten brauche ich, um die Seiten auszuliefern, Fehler zu finden und Angriffe abzuwehren. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; mein berechtigtes Interesse ist der sichere und stabile Betrieb. Die Logdateien werden nach spätestens 14 Tagen gelöscht, es sei denn, ein konkreter Sicherheitsvorfall erfordert eine längere Aufbewahrung zur Aufklärung. Eine Zusammenführung mit anderen Daten findet nicht statt.

Zur Fehlersuche überträgt der Server die Logdateien zusätzlich über eine verschlüsselte Verbindung an einen Speicher, den ich selbst betreibe und der bei mir in Deutschland steht. Ein Dienstleister ist dabei nicht beteiligt. Dort gelten derselbe Zweck und dieselbe Löschfrist von 14 Tagen.

## 5. Verschlüsselung und Zertifikate

Alle Seiten werden nur über HTTPS ausgeliefert. Die TLS-Zertifikate stellt die gemeinnützige Zertifizierungsstelle Let's Encrypt (Internet Security Research Group, USA) aus. Dabei werden keine Daten von Besucherinnen und Besuchern an Let's Encrypt übermittelt.

## 6. Chat auf wuffchat.de

Auf wuffchat.de kannst du mit Balu chatten, einem **KI-Chatbot**. Balu ist kein Mensch; seine Antworten erzeugt ein Sprachmodell. Sie ersetzen keine Beratung durch eine Hundetrainerin, einen Hundetrainer oder eine Tierärztin, einen Tierarzt.

**Welche Daten verarbeitet werden**

- der Text deiner Nachrichten und Balus Antworten (Gesprächsverlauf),
- eine zufällige Sitzungskennung, die das Gespräch zusammenhält,
- deine IP-Adresse, um Missbrauch und Kosten zu begrenzen (Anzahl Nachrichten und neuer Gespräche pro Adresse). Sie wird dafür nur als Prüfsumme (Hash) mit einem zufälligen Schlüssel gespeichert, der bei jedem Neustart neu erzeugt wird,
- ein Cookie `wuffchat_trial` mit dem Wert „1“ oder „2“, das zählt, wie viele der zwei Probegespräche in diesem Browser schon geführt wurden. Es enthält keine Kennung, wird nur an app.wuffchat.de zurückgeschickt und läuft nach 30 Tagen ab. Du kannst es jederzeit in deinem Browser löschen.

Bitte gib im Chat **keine Namen, Kontaktdaten, Gesundheitsdaten oder andere sensible Angaben** zu dir oder anderen Personen ein. Für die Hundefrage brauchst du sie nicht.

**Wie lange**

Gesprächsverlauf, Sitzungskennung und die Zähler pro IP-Adresse liegen nur im Arbeitsspeicher des Servers und werden nicht auf Festplatte oder in eine Datenbank geschrieben. Ein Gespräch wird spätestens eine Stunde nach der letzten Nachricht gelöscht, die Zähler pro IP-Adresse spätestens nach 24 Stunden, beides außerdem bei jedem Neustart des Dienstes. In den Protokollen des Chatdienstes werden keine Gesprächsinhalte gespeichert.

**Weitergabe an OpenAI**

Um eine Antwort zu erzeugen, wird der bisherige Gesprächsverlauf an die Programmierschnittstelle (API) von OpenAI übermittelt. Vertragspartner und Auftragsverarbeiter ist die OpenAI Ireland Ltd, 1st Floor, The Liffey Trust Centre, 117–126 Sheriff Street Upper, Dublin 1, D01 YC43, Irland. Deine IP-Adresse wird dabei nicht an OpenAI übermittelt; die Anfrage kommt vom Server.

- Ich habe OpenAI angewiesen, die Anfragen nicht zu speichern (Einstellung `store: false`). OpenAI nutzt über die API übermittelte Daten nach eigenen Angaben nicht zum Training seiner Modelle.
- OpenAI kann Anfragen zur Erkennung von Missbrauch bis zu 30 Tage aufbewahren und danach löschen, sofern keine gesetzliche Pflicht zur längeren Aufbewahrung besteht.
- OpenAI kann Daten auch in den USA verarbeiten. Grundlage dafür sind die Standardvertragsklauseln der EU-Kommission im Vertrag zur Auftragsverarbeitung von OpenAI (Art. 46 Abs. 2 lit. c DSGVO).

**Rechtsgrundlage**

Die Verarbeitung der Nachrichten ist nötig, um dir den Chat bereitzustellen, den du selbst nutzt (Art. 6 Abs. 1 lit. b DSGVO). Die Verarbeitung der IP-Adresse und das Cookie zur Begrenzung von Missbrauch und Kosten beruhen auf meinem berechtigten Interesse an einem sicheren, bezahlbaren Betrieb (Art. 6 Abs. 1 lit. f DSGVO). Das Cookie ist für den von dir gewünschten Chat unbedingt erforderlich, weil er als kostenlose Vorschau auf zwei Gespräche pro Person begrenzt ist; deshalb ist keine Einwilligung nötig (§ 25 Abs. 2 Nr. 2 TDDDG).

## 7. Reichweitenmessung

Auf attentionmatters.dev möchte ich wissen, welche Seiten gelesen werden und woher Besuche kommen. Dafür nutze ich die Software Umami auf separater Infrastruktur, die ich selbst betreibe. Dein Browser schickt die Meldung an meinen Server bei Hetzner (Abschnitt 3), der sie dorthin weiterleitet. Ein weiterer Dienstleister ist nicht beteiligt. Gespeichert werden die aufgerufene Seite, die Domain, von der du kommst, Kampagnen-Angaben im Link, Klicks auf Kontaktlinks, der Zeitpunkt sowie Browser, Betriebssystem und Gerätetyp.

Aus deiner IP-Adresse und deiner Browser-Kennung wird eine Prüfsumme gebildet, die täglich wechselt. So kann ich Aufrufe eines Tages zusammenzählen, dich aber nicht über mehrere Tage wiedererkennen. Deine IP-Adresse wird dafür nicht gespeichert. Es werden keine Cookies gesetzt.

Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; mein berechtigtes Interesse ist es, die Inhalte zu verbessern. Einzeldaten lösche ich nach 90 Tagen, in Sicherungskopien spätestens 14 Tage danach. Danach bleiben nur Monatssummen, die keinem einzelnen Besuch zugeordnet sind. Sendet dein Browser das Signal „Do Not Track“ oder „Global Privacy Control“, wird nicht gezählt.

## 8. Kontakt per E-Mail

Wenn du mir eine E-Mail schreibst, verarbeite ich deine Adresse und deine Nachricht, um zu antworten (Art. 6 Abs. 1 lit. b oder f DSGVO). Ich lösche die Korrespondenz, sobald sie erledigt ist und keine gesetzlichen Aufbewahrungspflichten entgegenstehen. Mein E-Mail-Postfach liegt bei Google Workspace; Anbieter ist die Google Cloud EMEA Limited, 70 Sir John Rogerson's Quay, Dublin 2, Irland, als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO. Google kann Daten auch in den USA verarbeiten; Grundlage ist die Zertifizierung von Google nach dem EU-US Data Privacy Framework (Art. 45 DSGVO), ergänzend die Standardvertragsklauseln der EU-Kommission.

## 9. Externe Links

Die Seiten verlinken auf andere Angebote, etwa auf GitHub. Erst wenn du einen solchen Link anklickst, verlässt du meine Seiten; dann gilt die Datenschutzerklärung des jeweiligen Anbieters.

## 10. Deine Rechte

Du hast das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und auf Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21). Schreib mir dafür einfach eine E-Mail.

Da Chatverläufe nur kurz im Arbeitsspeicher liegen und keinem Namen zugeordnet sind, kann ich sie nach dem Gespräch in der Regel nicht mehr finden oder herausgeben.

Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel bei der für meinen Wohnsitz zuständigen Behörde: Der Landesbeauftragte für den Datenschutz und die Informationsfreiheit Baden-Württemberg, Lautenschlagerstraße 20, 70173 Stuttgart, www.baden-wuerttemberg.datenschutz.de.

## 11. Änderungen

Ich passe diese Erklärung an, wenn sich die Seiten oder die Rechtslage ändern. Es gilt die jeweils hier veröffentlichte Fassung.
