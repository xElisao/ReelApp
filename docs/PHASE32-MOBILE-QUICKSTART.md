# Phase 32 – Smartphone-Schnellstart direkt im Pilotzugang

**Stand:** 27.12.2026 · ausschließlich geschützter Entwicklungsbranch
`feature/velocut-2-video-analysis`; `main`, Stripe und Kundendaten bleiben unberührt.

## Anlass: erster freiwilliger iPhone-Bedienungstest

Die erste eingeladene Testperson konnte ein Video und gültiges
Feedback bereitstellen. Beim erstmaligen Upload wurden jedoch
`Video und Demo-JSON passen nicht zusammen` gemeldet. Die
iPhone-Dateiverwaltung sowie die Unterschiede zwischen einer
**Original-MP4** aus dem entpackten Test-ZIP und einem möglicherweise
von einer Chat-App/Fotomediathek umgewandelten Video erforderten Hilfe.
Auch eine kurze Erklärung der wesentlichen Schritte wurde im
Feedback ausdrücklich gewünscht.

**Befund:** Der Test beweist die Bedienbarkeit unter Hilfestellung,
aber nicht die vollständig eigenständige Erstnutzung; die
manuell vorbereiteten Hotel-Szenen liefern **keine Aussage über
KI-Highlight-Erkennung oder reale Zahlungsbereitschaft**.

## Implementierte Minimalverbesserung

In `staging_app.py`, direkt **nach erfolgreicher Passwort-Anmeldung**
und **vor dem Video-Upload**, erscheint eine Streamlit-
`expander`-Anleitung `📱 Erste Schritte am Handy – Hotel-Demo
(ca. 10 Minuten)`:

- Für die eingeschränkte **Pilotrolle standardmäßig aufgeklappt**,
  für Entwickler nur optional aufklappbar.
- Schritt 1: Hotel-Demo-ZIP auf dem Smartphone speichern und in
  der Dateien-App (iPhone) bzw. im Dateimanager (Android) entpacken.
- Schritt 2: Die MP4 aus dem entpackten Ordner über
  „Dateien / Durchsuchen“ auswählen, **nicht** über
  die Fotomediathek oder als separat verschicktes Video;
  dann dazugehörige JSON-Datei unter
  `Szenen-Vorschau ohne neue KI-Analyse` importieren,
  Zuordnung bestätigen und Vorschau erzeugen.
- Schritt 3: Beide Szenen auswählen, stummes 9:16-Reel
  wahlweise als 1080×1920 aus Original exportieren
  und auf Wunsch Titel/Schlusszeile hinzufügen.
- Schritt 4: Freiwilliges Feedback als JSON herunterladen.
- Klare Kennzeichnung: **Demo-Zeitfenster wurden manuell gewählt**,
  Test ohne KI-Analyse und ohne neue OpenAI-API-Kosten.
- Wenn der Originalvideo-SHA-256 nicht zur Demo-JSON passt,
  folgt auf die bestehende Fehlermeldung im Demo-Import
  ein **konkreter Hinweis für den iPhone-Dateiimport**.
  Die strikte Quellhashprüfung bleibt erhalten.

## Grenzen und Risiko

- Keine neuen Abhängigkeiten, keine weiteren API-Aufrufe,
  keine Änderung an Passwort-/Secret-Logik.
- Keine automatische Entpackfunktion auf dem Server,
  keine Umgehung der Hashprüfung oder Freischaltung
  der kostenpflichtigen KI-Auswertung.
- Es wird nur eine verständlichere Bedienhilfe angeboten;
  **ob sich der mobile Erststart damit tatsächlich verbessert,
  muss eine weitere unabhängige Person praktisch bestätigen**.
- Nach dem ersten Test wurde Streamlit-Viewer-Freigabe
  laut Betreiber entzogen, `STAGING_PILOT_PASSWORD_1`
  aus Secrets entfernt und App neu gestartet.
  Das alte Pilotpasswort wurde nach Betreiberangaben
  **abgewiesen**, während der Entwicklerzugang funktionierte.
  Damit ist der Widerruf in einem manuellen Browser-Test
  bestätigt; keine Secrets wurden gespeichert.
- Die Test-App bleibt laut Betreiber auf Streamlit-
  Plattformebene **privat**. Nach dem nächsten Deploy
  erfolgt eine manuelle UI-Sichtkontrolle im Entwicklerzugang.

## Nächste Validierung

1. GitHub Actions: komplette Offline-Testsuite inkl.
   neuer UI-Sicherheitstests und Python 3.12/3.13.
2. Entwickler prüft `LAB_BUILD = "Handyhilfe 1 | 2026-12-27"`,
   klappt die neue Anleitung auf und kontrolliert Lesbarkeit
   auf Smartphone-/Desktopbreite.
3. **Nicht unmittelbar das gleiche Nutzerfeedback als
   Validierung der Verbesserung ausgeben.** Erst ein späterer
   unabhängiger Smartphone-Test zeigt, ob die Hilfe
   ausreicht oder der ZIP-/JSON-Import grundsätzlich
   vereinfacht werden muss.


## CI-Ergebnis – 27.12.2026

Nach Implementierung, Versionswechsel und Korrektur
einer historischen Build-Namen-Prüfung wurde der vollständige
Staging-Testlauf
[`52094781212`](https://github.com/xElisao/ReelApp/actions/runs/52094781212)
auf Commit
[`e6eb64c2`](https://github.com/xElisao/ReelApp/commit/e6eb64c2b76281301f02ffbd0f214ee2a9021255)
**erfolgreich abgeschlossen**:

- **228 von 228 Unit-Tests bestanden.**
- Staging-Abhängigkeitschecks Python **3.12 und 3.13**
  jeweils erfolgreich.
- Fünf neue Tests prüfen Syntax, Position/Öffnungszustand der
  Handy-Kurzanleitung nach Authentifizierung, Inhalt zur
  MP4-/JSON-Dateiauswahl, spezifische SHA-Mismatch-Hilfe
  und unveränderte KI-API-/Zugangssperre.
- Die alte Demo-Testannahme eines dauerhaft festen
  `LAB_BUILD`-Strings wurde von der Version entkoppelt;
  die tatsächlichen Demo-Sicherheitsprüfungen bleiben erhalten.
- **Noch nicht manuell abgenommen:** Darstellung der
  neuen Anleitung in der tatsächlich bereitgestellten
  Streamlit-App auf Smartphone und Desktop.


## Manuelle Sichtkontrolle der bereitgestellten App (27.12.2026)

Nach erfolgreicher CI-Prüfung wurde der Betreiber angewiesen,
die geschützte Staging-App mit dem Entwicklerzugang neu zu laden
und die Kennzeichnung **„Handyhilfe 1 | 2026-12-27“**
sowie den aufklappbaren Bereich
**„📱 Erste Schritte am Handy – Hotel-Demo“** zu suchen.
Der Betreiber antwortete **„sichtbar“**.

**Status:** Anwesenheit des neuen Builds und des Bereichs in
der bereitgestellten geschützten App **vom Betreiber bestätigt**.
Noch **nicht** ausdrücklich verifiziert wurden das Aufklappen,
die vollständige Lesbarkeit der Anleitung am Smartphone,
die Fehlerhilfe bei falscher MP4 oder ein
weiterer unabhängiger Pilotdurchlauf.
Das Ergebnis ist keine vollständige Browser-/Usability-Abnahme.


## Anleitung vom Betreiber geöffnet und als lesbar bestätigt (27.12.2026)

Nach der zuvor bestätigten Sichtbarkeit des neuen Builds wurde der
Betreiber gebeten, die aufklappbare Anleitung
**„📱 Erste Schritte am Handy – Hotel-Demo“** zu öffnen und zu
prüfen, ob alle vier Schritte bis zum Feedback vollständig lesbar
sind. Seine Rückmeldung war **„lesbar“**.

**Status:** Manuelle **Lesbarkeitsprüfung durch den Betreiber**
in der geschützten Staging-App bestanden. Dies ist **keine
unabhängige Smartphone-Usability-Validierung**; insbesondere
bleiben ein erneuter mobiler Dateiupload und die tatsächliche
Fehlerbehebung mit einem weiteren Testnutzer ungetestet.
Die Pilotpasswörter bleiben nach Abschluss des ersten Tests
deaktiviert. **Nächster sinnvoller Schritt:** vor erneuter
Einladung einen unabhängigen Betreiber einer kleinen Unterkunft
für späteren freiwilligen Produkttest finden; keinen Zugang
vorzeitig öffnen, keine kostenpflichtige KI-Analyse auslösen.
