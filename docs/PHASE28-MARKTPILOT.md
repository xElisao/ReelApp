# Phase 28 – VeloCut-Marktpilot (18.12.2026)

**Geltung:** ausschließlich geschützte Streamlit-Test-App im Branch
`feature/velocut-2-video-analysis`; `main`, Stripe, öffentliches Angebot und Analysepipeline
bleiben unverändert.

## Geschäftshypothese – ausdrücklich unbewiesen

Erste **Testzielgruppe:** kleine Hotels, Pensionen und Ferienunterkünfte,
die bereits kurze eigene Videoaufnahmen besitzen, aber nicht regelmäßig
professionell schneiden. Es ist eine **reversible Hypothese** und keine
endgültige Positionierung, keine nachgewiesene Zahlungsbereitschaft und
keine Aussage über die Größe dieser Zielgruppe.

**Wertversprechen, zu überprüfen:**
„Aus kurzen eigenen Handyvideos entsteht mit wenigen Schritten ein
Hochformat-Reel mit passenden Szenen, Firmenfarben und optionalem Logo.“

Es besteht erheblicher Wettbewerb (u. a. CapCut, OpusClip, Vizard).
Bloße Unterstützung von KI-Reels ist kein Alleinstellungsmerkmal.

## Pilot – erster realer Validierungszyklus

- 10–20 **unabhängige** Personen aus der Testzielgruppe,
  nach Möglichkeit unterschiedliche Betriebe; keine positiven Antworten
  aus eigener Entwicklerperspektive als Kundennachweis werten.
- Mit Einverständnis: eigene, zur Verarbeitung freigegebene 20–60-s-
  Aufnahmen verwenden, 2–3 Szenen auswählen, Reel exportieren.
- Testaufgabe ohne Hilfe: „Erstelle ein kurzes Reel mit den schönsten
  Ansichten deiner Ferienunterkunft.“ Dauer und benötigte Hilfe
  während des gesamten Wegs dokumentieren.
- Danach 1–5 Punkte für Ergebnisnutzen, Szenenauswahl und Bedienbarkeit
  sowie die Frage nach einem **kostenpflichtigen Test** und freiwillig
  einem Preisband erfassen. Absicht ist **nicht** tatsächlicher Kauf.
- Nach Möglichkeit direkt einen **realen kostenpflichtigen Pilotvertrag**
  bzw. eine unabhängig überprüfbare Kaufzusage testen, bevor
  Zahlungsbereitschaft als bestätigt gilt. Keine unbezahlten Zusagen
  zu zahlenden Kunden zählen.

## Vorläufige Entscheidungskriterien (keine Marktstatistik)

Bei 15 Tests als Lernschwelle, nicht Erfolgsprognose:
- mindestens 10 können ohne Hilfe einen brauchbaren Reel-Export abschließen;
- mindestens 10 bewerten den Nutzen mit 4/5 oder 5/5;
- mindestens 10 bewerten die Szenenauswahl mit 4/5 oder 5/5;
- mindestens 3 unabhängige Betriebe sind bereit, einen konkreten
  kostenpflichtigen Pilotversuch tatsächlich zu beginnen.

Werden diese Schwellen verfehlt, **keine breite Vermarktung**;
erst Ursachen, Zielgruppe oder Workflow prüfen. Auch wenn sie
erreicht werden, sind größere Tests nötig; keine Marktprognose.

## Technische Umsetzung für Pilotfeedback

Nach **erfolgreichem** Reel-Export zeigt die geschützte App einen
optional aufklappbaren 2-Minuten-Markttest. Die sechs Pflichtfelder
sind Gruppe, Abschluss ohne Hilfe, Nutzen, Szenenauswahl,
Bedienbarkeit und Interesse an einem kostenpflichtigen Test.
Preisband und max. 400 Zeichen Kommentar sind optional.

- Modul `pilot_feedback.py` validiert Antworten unabhängig von Streamlit.
- Export als `velocut_pilot_feedback.json` **nur durch ausdrücklichen
  Download**, nicht automatisch dauerhaft gespeichert oder an Dritte übertragen.
- Absichtlich **keine** Upload-Hashes, Bilddateinamen, Videos, Kontaktdaten,
  IPs, API-Keys oder Sessionkennungen in der JSON-Struktur.
  Freitext darf keine persönlichen Informationen enthalten.
- Kein neuer KI-Aufruf oder API-Verbrauch für den Fragebogen.
- Keine neue allgemeine Accountdatenbank und keine Änderungen an Stripe.
- JSON-Dateien können später nur nach ausdrücklicher Freigabe und
  manueller Bereitstellung ausgewertet werden.
- CI prüft die Validierung, das JSON-Schema und die UI-Einbettung.

## Nächste Schritte und Grenzen

1. Reboot der Staging-App; Kennung `Marktpilot 1 | 2026-12-18`
   kontrollieren. Mit gespeicherter JSON-Analyse ohne neue KI
   ein Reel exportieren und den freiwilligen Fragebogen prüfen.
2. **Erst danach** echte Testpersonen gewinnen; Video-Rechte und
   Einverständnis für externe KI-Bildverarbeitung sicherstellen.
3. Pro Test Zeit, Hilfe und offene Einwände zusätzlich getrennt
   dokumentieren (keine privaten Kundendaten im GitHub-Repo).
4. Rückmeldungen der ersten 10–20 Teilnehmenden auswerten, bevor
   zusätzliche KI-Schnittfunktionen oder eine Verkaufsseite entstehen.

Es wurden **noch keine** echten Pilotkunden rekrutiert und keine
Zahlungen oder Marktakzeptanz nachgewiesen.

## CI-Abnahme – 18.12.2026

Der implementierende Commit
[`68692d2d`](https://github.com/xElisao/ReelApp/commit/68692d2d54ffeb62c17e7dd48e97a143013ec5df)
wurde in
[GitHub Actions `50272356134`](https://github.com/xElisao/ReelApp/actions/runs/50272356134)
geprüft:

- **209 / 209 automatisierte Tests erfolgreich** (zuvor 204).
- Zusätzlich ausgeführte Tests sichern JSON-Struktur, Wertebereiche,
  leere/unzulässige Antworten, Freitextlänge und freiwilligen
  Feedbackbereich **nur nach erfolgreichem Videoexport** ab.
- Die neue UI ruft keine weitere KI-Analyse auf.
- Staging-Abhängigkeitsprüfungen unter **Python 3.12 und 3.13 erfolgreich**.
- Die Tests beweisen noch nicht, dass die Fragen von echten
  Testpersonen verstanden werden oder dass jemand für VeloCut
  bezahlen wird. Es wurden noch keine Pilotkunden kontaktiert.
- Nächste manuelle Abnahme:
  `Marktpilot 1 | 2026-12-18` nach Reboot sichtbar, mit bereits
  gespeicherter JSON-Auswertung ein Reel exportieren und den
  freiwilligen Feedback-Download prüfen.

## Manueller UI-Sichttest (18.12.2026)

Nach dem Neustart der geschützten Staging-Test-App hat der Nutzer
einen Screenshot des aufgeklappten Bereichs
**„Freiwilliger Markttest (ca. 2 Minuten)“** übermittelt.

**Visuell bestätigt:**
- Aufklappbereich und Hinweise zu freiwilliger Rückmeldung,
  JSON-Download und nicht automatischer Weitergabe werden angezeigt.
- Die fünf im Screenshot sichtbaren Dropdown-Fragen sind gerendert:
  Nutzergruppe, Abschluss ohne Hilfe, Nützlichkeit des Reels,
  Szenenqualität und Einfachheit der Bedienung.
- Die initialen Platzhalter „Bitte auswählen“ bzw.
  „Bitte bewerten“ erscheinen wie erwartet.

**Noch nicht anhand des Screenshots bestätigt:**
- Die darunterliegenden Fragen, das vollständige Pflichtfeld-
  Verhalten und der Download-Button liegen außerhalb des Bildausschnitts.
- Ein tatsächlicher JSON-Download sowie dessen Inhalt wurden noch
  nicht durch einen manuellen Praxistest bestätigt.
- Es liegt keine Rückmeldung eines unabhängigen Pilotkunden vor;
  Entwickler-/Eigentümer-Tests dürfen nicht in die Marktvalidierung
  eingerechnet werden.

**Nächster Test:** Formulardaten nur als technische Testeingaben ausfüllen,
`velocut_pilot_feedback.json` herunterladen und JSON-Struktur
gegen `pilot_feedback.py` prüfen; keine erneute KI-Analyse erforderlich.

## Manueller JSON-Downloadtest (18.12.2026)

Nach dem im Screenshot bestätigten Formular-Sichttest wurde eine
tatsächlich über die geschützte Staging-Test-App heruntergeladene
Datei `velocut_pilot_feedback.json` vom Eigentümer im Chat bereitgestellt.

**Ergebnis: Manueller Feedback-Download technisch bestanden.**

- JSON-Datei erfolgreich dekodiert und als Objekt erkannt.
- `schema_version=1` und `product="VeloCut 2.0"` korrekt.
- Alle vorgesehenen Pflichtfelder vorhanden, keine zusätzlichen
  äußeren Schlüssel.
- `ratings_1_to_5`: genau die drei vorgesehenen Kategorien;
  alle Werte sind ganze Zahlen zwischen 1 und 5.
- Nutzergruppe, Abschlussstatus, Testkauf-Antwort und Preisband
  entsprechen den erlaubten `pilot_feedback.py`-Auswahlwerten.
- Freitext innerhalb des 400-Zeichen-Limits; Hinweis zur
  Interpretation als unverbindliche Selbstauskunft vorhanden.
- Keine Kontakt-, Video-, Datei-Hash- oder Sessionkennungen
  unter den JSON-Schlüsseln.
- **10/10 lokale Prüfkriterien bestanden.**
- Die individuelle JSON-Datei und Rohantworten wurden aus
  Gründen der Datenminimierung **nicht** in GitHub gespeichert.

**Produktfeedback (nur als interne qualitative Lernchance):**
Bei der begleitenden Nutzung fällt die Qualität der automatischen
Szenenauswahl als weiteres Verbesserungsthema auf.
Die Antworten stammen von einem begleiteten Eigentümer-Test und
werden **nicht** als unabhängige Kundendaten, Marktakzeptanz,
Zahlungsbereitschaft oder Pilotumsatz gezählt.

**Status:** Fragebogen-Sichttest und tatsächlicher JSON-Download
abgeschlossen. Offene Schritte: selbstständiger Test durch
10–20 unabhängige Personen aus der Pilotzielgruppe, Erfassung
der benötigten Hilfestellung und reale Kauf- bzw.
Pilotvereinbarungen. Es wurde noch niemand kontaktiert.
