# Phase 29 – Begrenzter Pilotzugang ohne KI-API-Kosten

**Datum:** 18.12.2026  
**Status:** Implementierung im geschützten Entwicklungsbranch; **noch kein
tatsächlicher externer Zugriff freigeschaltet**.

## Ziel

Die ersten drei **unabhängigen Testpersonen** dürfen die Reel-Bearbeitung,
den Export aus Originalvideos und den freiwilligen Feedbackbogen prüfen,
**ohne das Entwicklerpasswort zu erfahren** oder weitere kostenpflichtige
OpenAI-Auswertungen auszulösen. Kein öffentlicher Produktlaunch und
keine Änderungen an `main`, Stripe oder Kundendaten.

## Zugangstrennung

- Bestehendes Entwickler-Secret: `STAGING_ACCESS_PASSWORD` (mind. 16 Zeichen).
  Entwickler kann die bisherige Analyse und alle Testwerkzeuge weiter nutzen.
- Optional bis zu drei voneinander getrennte Streamlit-Server-Secrets:
  `STAGING_PILOT_PASSWORD_1`, `STAGING_PILOT_PASSWORD_2`,
  `STAGING_PILOT_PASSWORD_3`.
- Jedes Pilotpasswort: **mindestens 20 zufällige Zeichen** und
  **verschieden** von Entwicklerpasswort und den anderen Pilotpasswörtern.
  Zu kurze, doppelte, fehlende oder mit dem Entwicklerpasswort identische
  Geheimnisse aktivieren **keinen** entsprechenden Testzugang.
  Das Repository enthält **keine realen Passwörter oder Default-Zugänge**.
- Serverauthentifizierung liefert Rolle `developer` oder `pilot:1..3`.
  Der Login zeigt keine getrennte Entwicklerpasswort-Eingabe.
- Bei Rollenwechsel, abgelaufenem bzw. rotiertem Server-Secret
  werden die bisherigen Streamlit-Sitzungsdaten inkl. Clips/Reports
  gelöscht; Logout entfernt dieselben Daten. Bestehende
  `velocut_lab_authenticated`-Sessions können die neue Authentifizierung
  nicht umgehen.
- Die drei Passwortplätze lassen sich **einzeln durch Entfernen/Rotieren
  der zugehörigen Secrets sperren**. Änderungen der Secrets und
  erneuter App-Start sind Deployment-/Betreiberaufgaben, keine GitHub-Commits.

## Fähigkeiten und Begrenzung im Pilotmodus

**Erlaubt:**
- Zusammenpassendes eigenes Video plus **bereits vorbereitetes**
  VeloCut-Analyse-JSON hochladen.
- Vorschau, Szenenauswahl, lokale Schnittbearbeitung, Firmenfarben,
  Textdesign, Social-Schutz und 540p-/1080p-Export.
- Feedback als JSON ausdrücklich herunterladen (keine automatische
  Weitergabe). Pro Person eigene Sitzung.

**Nicht erlaubt:**
- `Inhalt und Wunsch analysieren` (UI nicht vorhanden und
  serverseitiger API-Pfad durch Rolle ausgeschlossen).
- Zugriff auf den Entwicklerzugang über das Pilotpasswort.
- Freier Zugriff ohne gültiges Secret.

Der Entwicklerzugang benötigt weiterhin den `OPENAI_API_KEY`; der
Pilotzugang kann **ohne konfigurierten API-Key** arbeiten. Der
Pilot-Workflow verwendet FFmpeg und vorhandene Analyseergebnisse,
**keinen neuen OpenAI-Aufruf**.

**Wesentliche Validierungsgrenze:** Da der Testende ein vorbereitetes
Analyseergebnis benötigt, misst der erste Pilot **nicht** das vollständige
selbstständige Erlebnis inklusive erstmaliger KI-Szenenerkennung.
Die Resultate sind ehrlich als *Export-/Bedienbarkeits-Pilot mit
vorbereiteten Szenen* zu kennzeichnen. Für einen späteren selbständigen
End-to-End-Test wäre gesonderte Budgetkontrolle und sichere KI-Freigabe
notwendig; eine Session-Quote wäre **keine** verlässliche API-Kostengrenze.

## Betreibereinrichtung (manuell; keine Passwörter im Chat/GitHub)

1. In der **separaten geschützten Streamlit-Test-App** unter Secrets
   individuell generierte starke Passwörter für die gewünschten
   `STAGING_PILOT_PASSWORD_1..3` setzen. Entwicklerpasswort und API-Key
   unverändert lassen. **Keine** Testpasswörter in Repository,
   Issue, Quellcode, Screenshots oder öffentliches Dokument schreiben.
2. App neu starten; Version
   `Pilotzugang 1 | 2026-12-18` bestätigen.
3. Zuerst selbst mit einem Pilotpasswort in einem privaten Browserfenster
   anmelden und kontrollieren: Kein Analysebutton; Upload +
   bereits passende JSON-Auswertung -> 2 Szenen -> Reel -> Feedback
   funktionieren. Teste auch einen ungültigen Zugang und Logout.
4. Zum Betatest nur einen **individuellen** Testzugang pro Person vergeben.
   Einen mit Einwilligung vorbereiteten, zugehörigen JSON-Bericht
   und ein passendes freigegebenes Video pro Pilot bereitstellen.
   Nie das Entwicklerpasswort weitergeben.
5. Nach jedem Test den betroffenen Passwortslot rotieren oder entfernen.
   Die drei ersten Tests sollten beaufsichtigt bzw. eng begrenzt
   durchgeführt werden, nicht öffentlich beworben.

## Datenschutz / noch offene Risiken

- Videos und JSON können vertrauliche Informationen enthalten. Für die
  erste Runde ausschließlich eigenes oder ausdrücklich freigegebenes
  Material und passende JSON-Auswertungen verwenden; keine Aufnahmen
  mit erkennbaren Gästen oder sensiblen personenbezogenen Daten.
- Die Streamlit-App hält Uploads und Vorschauen während einer Sitzung
  teilweise im RAM; temporäre lokale Dateien werden bei normalem
  Verlassen der Verarbeitung entfernt. Dies ist **keine formale
  DSGVO-/Security-Zertifizierung** und kein Beweis, dass Hosting/Logs
  keine Daten verarbeiten.
- Passwortschutz ist **keine globale Brute-Force-Abwehr**, keine
  belastbare Mandantentrennung und kein vollwertiges Kundenkonto.
  Vor breiter Öffnung: Hosting-Kontrollen/Rate-Limiting, Nutzungsbedingungen,
  Datenschutzhinweise, Speicher-/Löschkonzept und Kostenkontrolle prüfen.
- Der alte Bericht-Import verlässt sich zusätzlich auf die Bestätigung
  „dieselben Originalvideos“; ein JSON ist keine kryptografische
  Attestierung. Darum **vorbereitete Paare** bereitstellen.
- Für jetzt **keine** direkte Benutzerregistrierung, kein
  öffentliche Werbung, keine automatischen Einladungen und keine
  Änderung an bezahlten Plänen.

## Qualitätskriterien vor Weitergabe eines Pilotpassworts

- GitHub CI für Pilotzugangs-Commit erfolgreich; Auth-Unit-Tests,
  KI-Button-Rollensperre und Regression bestehender Exporttests.
- Browser-Test mit **echtem Pilotpasswort**, eigenem Testmaterial,
  altem JSON, vollständigem Export und Feedback-Download.
- Separater Negativtest: Pilot sieht keinen kostenpflichtigen
  Analysebutton; Entwickler-Login und Logout weiterhin korrekt.
- Erst nach bestandener manueller Abnahme drei Personen einladen.
  Diese Tests zählen **nicht** als Beleg für unbegleitete Nutzung
  der vollständigen KI-Pipeline.

**Status bei Implementierung:** Keine Secrets durch ChatGPT gesetzt,
keine Pilotpasswörter ausgegeben, keine externen Tester eingeladen.

## Bestätigter CI-Teststand – 18.12.2026

Nach einer kleinen Korrektur der Sitzungsbereinigung wurde der
Pilotzugang im Commit
[`b3bbc7ed`](https://github.com/xElisao/ReelApp/commit/b3bbc7ed3e98ff83761b9e41e388caecee4480b5)
durch GitHub Actions
[`50274915169`](https://github.com/xElisao/ReelApp/actions/runs/50274915169)
vollständig überprüft:

- **217/217 Unit-/Regressions- und echte FFmpeg-Videotests erfolgreich**.
- Staging-Abhängigkeitsprüfungen **Python 3.12 und 3.13 erfolgreich**.
- Neue Tests: Entwicklerrolle, nur gültige getrennte Pilotpasswörter,
  keine Default-Credentials, doppelte/schwache Secrets abgewiesen,
  Passwortrotation mit sofort ungültiger Session-Fingerprint-Prüfung,
  statische Sperre des OpenAI-Analysebuttons im Pilotmodus.
- Behebung im Code: Unangemeldete Sitzungen behalten das
  Login-Feld; veraltete oder ungültige angemeldete Sitzungen verlieren
  gespeicherte Analysen und Clips.
- Erste CI nach der Sitzungskorrektur schlug nur wegen einer zu
  breiten Testbehauptung zum alten Login-Schlüssel fehl;
  der Test prüft nun korrekt, dass der alte Login **nicht
  zur Authentifizierung** dient, sondern nur sicher entsorgt wird.
- **Nicht als erledigt markieren:** echte Server-Secrets konfigurieren,
  Test in einem separaten Browserfenster mit Pilotpasswort, Offline-Reel
  und Feedback-Download, falsches Passwort, Logout und
  Passwortrotation. Noch keine Einladung an Dritte.

**Freigabestatus:** Codebereit für geschützte manuelle Abnahme,
**noch nicht** öffentlich freigegeben oder für unabhängige Tester
aktiviert. Das Setzen realer Streamlit-Secrets ist ausdrücklich
eine Handlung des App-Betreibers, nicht über GitHub oder diesen Chat.


## Manueller Pilot-Login-Test (25.12.2026)

Der Betreiber hat in der geschützten Streamlit-Test-App einen separaten
Pilotzugang über `STAGING_PILOT_PASSWORD_1` in den App-Secrets
konfiguriert. Anschließend wurde der Login im privaten Browserfenster
mit dem Pilotpasswort **vom Betreiber als funktionierend bestätigt**.
Der Test wurde nicht per Browserautomation oder Serverlog von uns
unabhängig beobachtet. Keine Passwörter, Hashes oder Screenshots der
Secrets im Repository.

Nach der Rückmeldung zum zuvor angefragten Check gelten folgende
Punkte als **vom Betreiber gemeldet**:
- Login mit dem individuellen Pilotpasswort funktioniert.
- Der eingeschränkte Pilotmodus ist erreichbar; die KI-Analysefunktion
  sollte dort ausgeblendet sein. Der einzelne UI-Zustand wurde nicht
  zusätzlich durch einen Screenshot nachgewiesen.

**Offen:** falsches Passwort, Logout, Passwortrotation und vollständig
lokaler Pilot-Workflow (Originalvideo + passendes gespeichertes
Analyse-JSON → Szenenvorschau → Reel-MP4 → freiwilliger Feedback-Download)
im gleichen Pilot-Browserfenster. Bis zur manuellen Abnahme keine
unabhängigen Testpersonen einladen. Keine neuen OpenAI-Aufrufe nötig.

## Manueller Pilot-Reel-Export (25.12.2026)

Der Betreiber hat nach dem erfolgreichen Login mit dem separaten
Pilotpasswort im privaten Browserfenster den nächsten Praxisschritt
als **„geht“** bestätigt. Der ausgeführte Test laut Anleitung umfasste
die Auswahl zweier vorhandener Vorschau-Szenen sowie
`Hochauflösend (1080 × 1920, Test)`,
`Originalvideos (mehr Bilddetails, Test)` und
`Ausgewählte Clips zu einem Reel verbinden`.

**Ergebnis: Reel-Erstellung/Anzeige im Pilotmodus vom Betreiber
bestätigt.** Dies ist eine manuelle Nutzerbestätigung, kein
unabhängiger Blick in Browser/Logs und keine zusätzlich
hochgeladene MP4 zur technischen Nachanalyse.

Es wurde für diesen Test keine neue KI-Analyse angefordert.
Die Anwendung sperrt den Analysepfad für Pilotrollen
serverseitig. Noch nicht abgeschlossen sind:
- freiwilliger Feedback-JSON-Download **innerhalb der Pilot-Sitzung**,
- Negativtest mit falschem Passwort, Logout und Passwortrotation,
- vollständige Freigabeprüfung vor Einladung unabhängiger Dritter.

**Es wurden weiterhin keine externen Tester eingeladen.**


## Manueller Feedback-Download aus Pilotrolle (25.12.2026)

Nach dem vom Betreiber bestätigten Pilot-Login und Reel-Export wurde
die Datei `velocut_pilot_feedback(1).json` direkt aus dem
eingeschränkten Pilotmodus im Chat zur technischen Prüfung bereitgestellt.

**Ergebnis: 12/12 lokale JSON-Validierungsprüfungen erfolgreich:**
gültiges JSON-Objekt, exaktes Schema und Feldset, Version,
Produktkennzeichnung, erlaubte Zielgruppe und Abschlussstatus,
genau drei Notenfelder mit Ganzzahlen von 1–5, zulässige Antworten
zu Testkauf und Preisband, Freitext-Limit und Interpretationshinweis.
Die Datei hatte 498 Bytes; sie enthielt keine zusätzlichen
äußeren Felder. Es wurde keine neue OpenAI-Analyse gestartet.

Die übermittelten Antworten dienen **ausschließlich** der
technischen Prüfung durch den Betreiber. Insbesondere zählt die
Test-Auswahl „Ferienunterkunft / kleines Hotel“ nicht als Aussage
eines tatsächlich befragten Hotelbetriebs; auch „ohne Hilfe“
und die Antwort „Ja“ auf die Kaufabsicht sind keine unabhängigen
Marktdaten, keine reale Zahlung und kein Nachweis unbeaufsichtigter
End-to-End-Nutzung. Individuelle Rohantworten und das JSON
werden **nicht in GitHub** abgelegt.

**Status:** Pilotrolle → vorbereitete Vorschau → Original-HD-Reel →
Feedback-Download ist nach Betreiberangaben manuell durchlaufen.
Für eine Freigabe an externe Personen sind noch
**Negativtest mit falschem Passwort, Logout und Passwortrotation**
sowie eine Prüfung des Hosting-/Datenschutzrahmens erforderlich.
Keine fremden Testpersonen eingeladen.


## Manueller Logout-Test im Pilotmodus (25.12.2026)

Der Betreiber hat den geführten Logout-Test im privaten Browserfenster
mit aktivem Pilotzugang durchgeführt und mit **„geht“** bestätigt.
Gemäß unmittelbar vorher gestellter Testanleitung wurde
**„Abmelden“** betätigt, die Passwort-Eingabeseite wieder angezeigt
und die Seite neu geladen. Nach Betreiberangaben blieb die Sitzung
auch nach dem Neuladen abgemeldet.

**Status:** manueller Logout inkl. Reload nach Betreiberangaben
bestanden. Das ist keine unabhängige Browser-/Serverprüfung.
Als nächste Sicherheitschecks sind das Abweisen eines falschen
Passworts und der Widerruf eines Pilotzugangs durch Rotation
oder Entfernung des Streamlit-Secrets offen. Vor externen
Testeinladungen auch Hosting und Datenschutz prüfen.


## Manueller Negativtest: falsches Pilotpasswort (25.12.2026)

Der Betreiber hat im privaten Browserfenster auf der Anmeldeseite
absichtlich ein **falsches Passwort** eingegeben und die Reaktion
auf die vorherige Testanleitung mit **„passt auch“** bestätigt.
Dies wird als nutzerbestätigter Negativtest gewertet: der Zugang
wurde verweigert und die Anwendung nicht geöffnet. Keine Passwörter
wurden im Repository gespeichert. Der Test wurde nicht über einen
unabhängigen Browser oder Serverlog beobachtet.

**Manueller Stand:** separater Pilot-Login, Vorschau, Original-HD-Reel,
Feedback-JSON, Abmeldung einschließlich Reload und Abweisung eines
falschen Passworts wurden vom Betreiber bestätigt. Die verbleibende
Zugangsprüfung ist die **serverseitige Widerrufbarkeit eines bereits
angemeldeten Pilotkontos** durch Entfernen/Rotieren des Secrets
`STAGING_PILOT_PASSWORD_1`, gefolgt von einem Reboot und Reload
der zuvor angemeldeten Sitzung. Vor externer Freigabe müssen außerdem
Hosting-/Datenschutzrahmen und Nutzungsrechte der Testvideos geklärt sein.


## Manueller Widerrufstest: Pilotpasswort entfernt (25.12.2026)

**Ergebnis: Widerruf nach Betreiberangaben bestanden.** Der Betreiber
hat sich im privaten Browserfenster mit dem gültigen Pilotpasswort
angemeldet, anschließend im normalen Browserfenster das Secret
`STAGING_PILOT_PASSWORD_1` aus den Streamlit-Secrets entfernt
und gespeichert sowie die Test-App neu gestartet. Beim Neuladen
des zuvor angemeldeten privaten Browserfensters erschien nach
der Rückmeldung **„gesperrt“** wieder die Anmeldeseite und
der bisherige Pilotzugang erhielt keinen Zugriff mehr.

Dies ist ein **manueller, vom Betreiber bestätigter Sicherheitstest**,
kein unabhängiger Zugriff auf Serverlogs. Keine Passwörter oder
sonstigen Geheimnisse wurden hier dokumentiert. Die automatische
Testsuite hatte bereits **217/217** bestanden.

**Gesamtstand der bisherigen manuellen Abnahme (Betreiberbestätigung):**
Pilotlogin, vorbereitete Szenenvorschau, Originalvideo-Reel-Export,
Feedback-JSON-Download, Logout inkl. Reload, Abweisung eines falschen
Passworts und Widerruf nach Entfernen des Secrets inkl. Reboot/Reload.
Die teure KI-Analysefunktion bleibt im Pilotmodus laut Code gesperrt.

**Aktueller Zugangszustand:** Durch das Entfernen von
`STAGING_PILOT_PASSWORD_1` ist **dieser Pilotplatz derzeit deaktiviert**.
Der erfolgreiche Widerruf ist kein Anlass, das alte Passwort
erneut zu verwenden. Für einen ersten externen Tester müsste
ein **neues, individuelles Pilotpasswort** als Secret eingerichtet werden.

**Vor einer tatsächlichen externen Einladung noch offen:**
Hosting-/Datenschutzrahmen und Nutzungsrechte für verwendete
Originalvideos/Analyse-JSON prüfen; Tester verständlich über
Pilotstatus, Datenverarbeitung und Grenzen informieren;
Pilotzugang nur an eine gezielt eingeladene Person weitergeben.
Ein externer Nutzertest wurde **noch nicht** durchgeführt.
