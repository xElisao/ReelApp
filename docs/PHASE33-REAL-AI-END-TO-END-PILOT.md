# Phase 33 – Echter KI-End-to-End-Test (Plan, noch nicht aktiviert)

**Datum:** 27.12.2026
**Branch:** `feature/velocut-2-video-analysis`; `main` und Stripe bleiben unverändert.

## Warum diese Phase nötig ist

Der erste fremde Test (iPhone, manuell vorbereitetes Pexels-Demo-JSON)
validierte **Editor-/Import-Bedienbarkeit mit dokumentierter Hilfe**.
Er validierte **keine KI-Auswahl**: Die zwei Demo-Zeitfenster wurden
im Vorfeld manuell bestimmt. Der Nutzer stellt deshalb zu Recht
die nächste Produktfrage: Kann eine unabhängige Person **ohne fertiges
JSON und ohne Hilfestellung** aus ihrem Originalvideo ein Reel erzeugen?

**Antwort/Produktentscheidung:** Ja, diesen End-to-End-KI-Pilot
vorziehen, noch **vor einem breiten Marktpilot mit Hotels**.
Der Nutzer kennt aktuell keinen Hotel- oder Ferienwohnungsbetreiber.
Ein weiterer Technik-/Bedienungstest mit einer Privatperson ist
zulässig, zählt aber **nicht** als Hotelmarktvalidierung.

## Der bereits vorhandene echte KI-Pfad

- `staging_app.py`: KI-Schaltfläche
  `🤖 Inhalt und Wunsch analysieren` ist **ausschließlich
  Entwicklerzugängen** sichtbar
  (`if not is_pilot ...`). Die Pilotrolle kann nur ein
  fertig erstelltes JSON importieren.
- `prototype_intent.py`: `analyze_files(..., model="gpt-4o-mini")`
  bewertet **lokal extrahierte einzelne Videobilder**
  und produziert beobachtete sowie empfohlene Zeitfenster;
  keine kontinuierliche Bewegung und kein Originalton werden
  vom Modell verstanden.
- 1–3 Videos mit bis zu 60 s pro Video im bisherigen
  Entwicklerpfad; technische Vorprüfung vor API-Aufruf.
- Die Entwickleroberfläche hat
  `refine = st.checkbox(..., value=True)`;
  die zusätzliche Detailanalyse kann weitere API-Kosten
  verursachen. Vorschau-/FFmpeg-Rendern und JSON-
  Wiederverwendung benötigen **keinen neuen OpenAI-Aufruf**.
- Die vorhandene technische Preflight-Prüfung begrenzt
  **einzelne Analysen**, aber nicht die Zahl der Klicks,
  Sitzungen oder Wiederversuche je Testperson.
- Der existente Pilotzugang ist **aus gutem Grund ohne KI**
  und darf ohne zusätzliche Schutzmaßnahmen nicht einfach
  mit dem Entwicklerpasswort ersetzt werden.

## Prüfplan in zwei Schritten

### 1. Kontrollierter Entwicklertest (zuerst)

Mit **eigenem oder ausdrücklich freigegebenem** Testvideo
(idealerweise 20–45 s, verschiedene erkennbare Ansichten,
keine Gäste, Kinder, Stimmen oder privaten Informationen):

1. Ein Originalvideo hochladen, kostenlos vorprüfen.
2. **Kein Demo-JSON laden.** Eigenen Wunsch eintippen,
   z. B. „Erstelle ein kurzes Hochkant-Reel mit den schönsten
   Ansichten dieser Unterkunft.“
3. Für den Kostensmoke-Test die Zusatzoption
   **„Interessante Stellen genauer untersuchen“ zunächst
   deaktivieren**. Ein **einziger bewusst gestarteter
   KI-Analyselauf** erzeugt erstmals die Szenenvorschläge.
4. Ergebnis-JSON **sofort lokal herunterladen und aufbewahren**;
   bei Problemen daran ohne neue API-Anfragen weiterarbeiten.
5. Mindestens zwei Vorschauen prüfen, passend auswählen,
   einen 9:16-Reel-Export erstellen, herunterladen.
6. Ergebnis technisch prüfen: Dimensionen, Länge,
   Audioeinstellung, tatsächliche Inhalte, fehlende
   Übergänge/Fehlgriffe; Kosten in API Usage separat prüfen.

**Keinen echten Aufruf auslösen, bevor der Betreiber
eine ausdrückliche Kostenfreigabe erteilt hat.**
Die Plus-Mitgliedschaft deckt die API-Berechnung nicht ab.

### 2. Unabhängiger echter Selbstbedienungstest (erst danach)

Einen **separaten, zeitlich eng freigegebenen
KI-Pilotmodus** programmieren; keinen Tester zum
Entwickler machen. Tester wählt selbst:
Original-MP4 → eigener Textwunsch → KI-Szenen →
Vorschau → manuelle Auswahl/Anpassung → 9:16-Reel →
freiwilliges Feedback. **Keine vorbereitete JSON nötig**.
Die Möglichkeit, das Analyse-JSON zu sichern und ohne
weitere API-Kosten wieder aufzunehmen, muss erhalten bleiben.

### Notwendige Schutzmaßnahmen VOR externer Freigabe

- Staging-App weiterhin **private Streamlit-Viewer**
  plus persönliches VeloCut-Pilotpasswort.
- Klarer Hinweis: Für eine KI-Analyse werden verkleinerte
  Standbilder über den OpenAI-API-Dienst verarbeitet;
  nur autorisierte Videos verwenden, keine vertraulichen
  Personen-/Gäste-/Kundendaten.
- KI-Testmodus zunächst streng begrenzen (ein Video,
  z. B. höchstens 30–45 s, höchstens eine normale Analyse
  je freigegebener Testnutzung; **keine** zusätzliche
  Detailanalyse; kostenträchtige KI-Funktion ausdrücklich
  bestätigen lassen).
- Ein **serverseitig verlässliches Nutzungslimit** ist
  nötig. Streamlit `st.session_state` allein ist
  **kein sicherer sitzungsübergreifender One-Shot-Quota**,
  da Sitzungen neu gestartet werden können und die
  lokale Cloud-Dateiablage nicht verlässlich dauerhaft ist.
  Ohne belastbare Quota kein unbeaufsichtigter Pilot.
- Für den verwendeten OpenAI-Schlüssel ein dediziertes
  API-Projekt bzw. eine eigene schlüsselbezogene Ausgabegrenze
  mit **durchgesetzter harter Kostenbegrenzung** konfigurieren;
  zusätzlich niedrige serverseitige Grenzen, Logging
  nichtvertraulicher Verbrauchsdaten und manuelle Überwachung.
  OpenAI weist ausdrücklich darauf hin, dass selbst
  **harte Spend-Limits verzögert greifen** und leicht
  überschritten werden können:
  https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform
- Der API-Schlüssel bleibt ausschließlich im
  Streamlit-Server-Secret und wird nicht an Nutzer,
  Frontend, JSON oder GitHub ausgegeben.
- Bei Abschluss Viewer-Freigabe/individuelles Passwort
  widerrufen, Reboot und Ablehnung erneut testen.
- Weiterhin keine Änderungen an `main`, Stripe,
  produktiven Benutzern, Rechnungen oder Kundenmedien.

## Erfolgskriterien und Grenzen

**Ein erfolgreicher Technik-/Bedienungstest:**
eine neue Person kann in möglichst 10–15 Minuten mit
1 Originalvideo und einem eigenen Wunsch
einen brauchbaren Reel-Export abschließen, ohne vorgegebene
Zeitfenster oder Schritt-für-Schritt-Hilfe; Auswahl,
Rendern und Dauer werden nachvollziehbar bewertet.

**Ein erfolgreicher KI-Qualitätstest:** die
empfohlenen Zeitfenster zeigen zum eingegebenen
Wunsch passende Ansichten, nicht nur zufällige oder
doppelte Abschnitte. Bei nur einem Video bleibt
dies ein früher Hinweis, **kein Qualitätsbeweis**.

**Nicht daraus ableiten:** Erkennung von Sprache/
Bewegung (bisherige Pipeline verwendet Standbilder),
vollständig automatischen professionellen Schnitt,
Musik-/Voiceover-Funktionen, echte Zahlungsbereitschaft
oder Nachfrage aus der Hotel-Zielgruppe.

**Status bei Erstellung dieses Dokuments:** Entscheidung
für Real-KI-E2E-Test als nächsten Meilenstein vorgeschlagen,
technischer Pfad geprüft. **Weder öffentliches
KI-Pilotrecht aktiviert noch eine API-Anfrage ausgeführt.**
Vor Implementierung: sichere Nutzungsgrenze und konkrete
Kostenfreigabe des Betreibers.


## Implementierter Entwickler-Kostenschutz (27.12.2026)

**Nur geschützter Entwicklerzugang, nicht für fremde Personen.
Standardzustand: gesperrt.** In `staging_app.py` und dem neuen
`ai_trial_guard.py` wurde für den allerersten echten KI-Smoketest
ein zusätzlicher, absichtlich eng gefasster Betriebsmodus angelegt.

- Serverseitiges Streamlit-TOML-Secret
  `STAGING_AI_SMOKE_TEST_ENABLED = true` **fehlt
  standardmäßig**; dann läuft aus der Entwickleroberfläche
  **kein bezahlter KI-Aufruf**. Der Schalter darf erst nach
  geprüfter API-Kostensicherung bewusst gesetzt werden.
- Einmalige, ausdrücklich anzuklickende Bestätigung des
  Betreibers zu einer aktivierten, **durchgesetzten API-Ausgabengrenze**.
  Die Checkbox selbst ist **keine Kostenkontrolle**.
- Maximal **ein** Video, höchstens **30 Sekunden** und **30 MB**,
  eigener Wunsch maximal **240 Zeichen**.
- Optionale KI-Detailanalyse ist deaktiviert
  (in der UI standardmäßig abgewählt und serverseitig
  abgewiesen). Die Pipeline verwendet weiterhin
  `gpt-4o-mini` und einzelne Standbilder.
- Das SDK wird mit `max_retries=0` initialisiert:
  keine automatischen Retry-Versuche des SDKs
  bei HTTP-Fehlern. Dies schränkt keine verborgenen
  providerseitigen Abrechnungsrisiken ein.
- Eine mit Thread-Lock geschützte, pro Python-Prozess
  geteilte `ProcessLocalTrialGate` erlaubt **nur einen
  Analyseversuch je laufendem Prozess**, auch bei zwei
  gleichzeitigen Klicks. Die Sperre wird unmittelbar
  vor dem bezahlten Analysepfad gesetzt und **nicht**
  bei Fehlern aufgehoben.
- **Grenze:** Ein Prozessneustart, eine neue Instanz
  oder der Austausch der App setzt diese Sperre
  zurück. Streamlit-Cloud-Daten sind nicht dauerhaft.
  Deshalb ist dies **kein revisionssicheres
  Nutzungs-/Ausgabenlimit** und der KI-Pilot
  bleibt für externe Tester **gesperrt**.
- Die bestehende Pilotrolle hat weiterhin
  **keinen KI-Analyse-Button** und keinen API-Zugang.
  Keine Änderungen an produktivem `main`, Stripe
  oder Kundenmedien; keine API-Anfragen beim
  Implementieren und Testen.

### Erforderliche manuelle Einrichtung VOR dem ersten kostenpflichtigen Test

1. Im OpenAI-API-Dashboard ein **separates Testprojekt**
   bzw. einen separaten API-Key erstellen; keine
   Schlüssel in Chat, GitHub oder Testvideos senden.
2. Für den speziell dafür vorgesehenen Key eine
   **durchgesetzte Ausgabengrenze unterhalb des
   zunächst vorgesehenen Testbudgets** aktivieren
   (beispielsweise USD 5 als vorsichtigerer
   nominaler Schwellenwert; dies ist keine
   Währungsumrechnung oder harte Euro-Garantie).
   Falls diese Funktion im API-Account **nicht**
   angeboten wird, **Test noch nicht freischalten**.
   Eine reine Budgetbenachrichtigung reicht nicht.
3. Der betreffende Key muss als serverseitiges
   `OPENAI_API_KEY`-Secret der Staging-App hinterlegt
   werden, ohne ihn in Chats/Issues zu kopieren;
   außerdem `STAGING_AI_SMOKE_TEST_ENABLED = true`
   als **TOML-Boolean**. Bestehende Entwickler- und
   Pilotpasswörter nicht ändern.
4. App neu starten, als Entwickler anmelden,
   Buildkennung **„KI-Kostenschutz 1 | 2026-12-27“**
   prüfen, ein kurzes eigenes Video hochladen,
   **keinen JSON-Demo-Import** verwenden,
   die Checkbox zur echten Analyse aktivieren,
   genau einmal auf die KI-Schaltfläche klicken.
5. Resultat-JSON downloaden, ab dann nur noch
   kostenfreie Vorschauen/Renderwege verwenden.
   Rechnungs-/Usage-Dashboard prüfen und Testschalter
   danach sofort wieder deaktivieren.

**Keine absolute Kostenobergrenze:** Auch ein
durchgesetztes OpenAI-Limit greift nach
Dokumentation möglicherweise verzögert.
Ausgabenlimits sind in USD und können
bereits durch andere Nutzung des gleichen Keys
bzw. dessen Projekts beeinflusst werden.
Eine öffentlich zugängliche Testrolle mit
unbegrenzter KI-Analyse wird hierdurch nicht
automatisch sicher.

OpenAI-Quellen:
https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform
und https://help.openai.com/en/articles/6614457-troubleshooting-api-usage-and-spend-limits

### Testabdeckung

`tests/test_ai_trial_guard.py` prueft gültige und
ungültige Video-/Anweisungsgrenzen, parallele
Einmalverwendung, Prozessreset und die
Entwickler-/Pilot-Trennung.
**Ein offline bestandener Test beweist noch
keine tatsächliche API-Abrechnung und keine
unabhängige Reel-Erstellung.**


## Erweiterter Kostenrahmen und CI-Abnahme (27.12.2026)

**Budgetentscheidung des Betreibers:** Nach einer anfänglichen
Orientierung von 5 € hat der Betreiber ausdrücklich erklärt,
dass bei Bedarf auch **gelegentlich bis ungefähr 20 €**
für die VeloCut-KI-Entwicklung akzeptabel sind.
Dies ist **keine Aufforderung, 20 € auszugeben** und
**keine automatische Freigabe beliebig vieler KI-Aufrufe**.
Der allererste Smoke-Test bleibt bewusst **eine
einzige Analyse eines bis zu 30 Sekunden langen Videos**,
ohne zusätzliche Detailanalyse. Der vorgesehene
Betrag pro Probe bleibt so niedrig wie möglich.
Vor einer etwaigen Erhöhung des API-Limits kann
eine gesonderte Entscheidung getroffen werden.

**Praktischer Startvorschlag:** Separates API-Projekt
und neuer API-Schlüssel für den VeloCut-Test.
Falls in der API-Konsole verfügbar, für diesen
Testschlüssel **ein durchgesetztes monatliches
Ausgabenlimit von etwa 5 USD** wählen.
Für das Projekt unter Limits ein eigenes Monatsbudget
mit ausdrücklich aktivierter Option
**„Enforce a hard limit“** setzen.
Ein bloßes **Spend-Alert** reicht nicht.
Nach der ersten Analyse tatsächliche Usage-Kosten prüfen.
Erst bei tatsächlichem Bedarf und erneuter Prüfung
kann der Rahmen schrittweise angehoben werden,
unter Beachtung der in USD geführten API-Abrechnung
und des vom Betreiber genannten ungefähr 20-€-Rahmens.

Laut aktueller OpenAI-API-Dokumentation (27.12.2026)
kann ein monatliches **hartes Schlüssel-Limit**
nur gesetzt werden, **wenn die Option im Projekt
verfügbar ist**. Projektlimits müssen über
**„Enforce a hard limit“** tatsächlich durchgesetzt
werden. **Die Durchsetzung kann verzögert erfolgen,
sodass der konfigurierte Dollarbetrag überschritten
werden kann**. Keiner dieser Mechanismen ist daher
eine mathematisch garantierte Euro-Kostenobergrenze.
Quelle:
https://help.openai.com/de-de/articles/9186755-managing-projects-in-the-api-platform

### Automatisierte Abnahme

Commit `cb8070ff3d507eda5be1d3a5b7f92b432aafa87b`
wurde in
[GitHub Actions 52095867243](https://github.com/xElisao/ReelApp/actions/runs/52095867243)
erfolgreich geprüft:
- **233/233 Offline-Tests bestanden.**
- Staging-Abhängigkeitschecks Python 3.12 und 3.13 erfolgreich.
- Weder GitHub Actions noch dieses Update haben
  einen kostenpflichtigen OpenAI-API-Aufruf ausgeführt.

**Ausstehend:** Neues Testprojekt und API-Key (nur
durch Betreiber in dessen privatem API-Dashboard),
API-Limits, geschützte Streamlit-Secrets,
manuelle App-Prüfung, danach ausdrücklich
gestarteter echter KI-Test mit eigener MP4.


## API-Projektlimit laut Screenshot eingestellt (28.12.2026)

Der Betreiber zeigte die **OpenAI-API-Projekteinstellungen** seines
neu erstellten Projekts **„VeloCut KI-Test“** als Screenshot.
In der Registerkarte **„Limits“** waren erkennbar:

- **Project spend limit: „Limit enforced“** (aktiv, nicht nur Warnung).
- **0,00 USD / 5,00 USD** aktueller monatlicher Projektverbrauch.
- Zusätzlich ein **Spend alert bei 100 % (5 USD)**.
- Der Projektlimit-Zyklus setzt laut UI in drei Tagen zurück.

Damit ist die **projektweite Ausgabengrenze anhand des Screenshots
vom Betreiber nachgewiesen**, nicht aber die API-Key-Zuordnung
und auch nicht das Verhalten bei einer tatsächlichen API-Anfrage.
Ein Limit kann verzögert greifen und folglich überschritten werden.
Es wurde weder der Projekt-Identifier noch ein API-Key oder
personenbezogenes Material gespeichert.

**Nächster Schritt:** im selben API-Projekt einen nur für VeloCut
bestimmten Secret-Key erstellen, aber **niemals in den Chat
oder in GitHub kopieren**. Vor einem realen KI-Aufruf muss dessen
Zuordnung geprüft und der Key ausschließlich als Streamlit-Secret
hinterlegt werden. `STAGING_AI_SMOKE_TEST_ENABLED` bleibt
bis zum bewussten Freigabeschritt deaktiviert.


## Eingeschränkter API-Testschlüssel erstellt (28.12.2026)

Der Betreiber hat im Projekt **VeloCut KI-Test** einen neuen
API-Schlüssel angelegt und die Erstellung mit **„Erstellt“**
bestätigt. Zuvor waren im vom Betreiber bereitgestellten
Screenshot unter **Restricted → Model capabilities**
ausschließlich **Chat completions = Request** und die anderen
sichtbaren Endpunkte **None** konfiguriert. Das Projekt-
Ausgabenlimit wurde zuvor als **5 USD / Monat, Limit enforced**
bestätigt. Für den Schlüssel selbst wurden ebenfalls **5 USD**
als festes monatliches Limit im Einstellungsfenster gezeigt.

**Status:** Erstellung und beabsichtigte restriktive
Berechtigungen vom Betreiber bestätigt; der tatsächliche
Schlüssel und seine vollständigen Eigenschaften wurden
**nicht eingesehen oder gespeichert**. Es ist noch **nicht**
bestätigt, dass der neue Schlüssel als `OPENAI_API_KEY`
in den Secrets der geschützten Streamlit-Test-App liegt.
Der standardmäßig gesperrte KI-Schalter
`STAGING_AI_SMOKE_TEST_ENABLED` darf vor dem
separaten Freigabeschritt nicht aktiviert werden.
**Keine kostenpflichtige Analyse gestartet.**


## Streamlit-API-Secret laut Betreiber aktualisiert (28.12.2026)

Nach Erstellung eines neuen, eingeschränkten API-Schlüssels im Projekt
**VeloCut KI-Test** wurde der Betreiber angewiesen, in der privat
bereitgestellten Streamlit-App ausschließlich den Wert von
`OPENAI_API_KEY` in **Settings → Secrets** zu ersetzen.
Der Betreiber bestätigte dies mit **„gespeichertz“**
(als „gespeichert“ interpretiert).

**Status:** Änderung des Streamlit-Secrets **vom Betreiber gemeldet**;
keine Einsicht in Schlüsselwert, Fingerabdruck oder das Secret selbst.
Die wirksame Übernahme nach App-Neustart ist **noch offen**.
Das KI-Secret `STAGING_AI_SMOKE_TEST_ENABLED` soll weiterhin
**fehlen bzw. false bleiben**, damit bis zur bewussten
Freischaltung **keine kostenpflichtigen KI-Aufrufe** starten.

**Nächster Schritt:** geschützte Streamlit-App neu starten,
danach die Entwickleransicht samt Buildkennung
`KI-Kostenschutz 1 | 2026-12-27` und die gesperrte KI-Funktion
im Browser prüfen. Keine Passwörter oder API-Schlüssel
im Chat oder GitHub hinterlegen.


## Streamlit nach Schlüsseltausch neu gestartet (28.12.2026)

Nach dem vom Betreiber bestätigten Austausch des serverseitigen
`OPENAI_API_KEY`-Secrets in der privat bereitgestellten Test-App
wurde ein Neustart erbeten. Der Betreiber bestätigte dies mit
**„nue gestartet“** (als „neu gestartet“ interpretiert).

**Status:** Streamlit-Reboot nach Key-Wechsel vom Betreiber bestätigt.
**Noch nicht verifiziert:** Sichtbarkeit des aktuellen Builds
`KI-Kostenschutz 1 | 2026-12-27`, Wirksamkeit des neuen API-Schlüssels
und die korrekte Darstellung der gesperrten KI-Analysefunktion.
Das Secret `STAGING_AI_SMOKE_TEST_ENABLED` darf vor dem
separaten Freigabeschritt nicht aktiviert werden. Es wurde
kein echter OpenAI-API-Aufruf ausgeführt.

**Nächster Schritt:** Entwicklerzugang öffnen, Buildkennung und
Hinweis `Kostenpflichtige KI-Analyse derzeit deaktiviert`
prüfen; keine Secrets oder Zugangsdaten veröffentlichen.


## Kostenschutz in der bereitgestellten Test-App sichtbar (28.12.2026)

Nach Austausch des eingeschränkten VeloCut-KI-Test-API-Keys in den
Streamlit-Secrets und Reboot wurde der Betreiber gebeten, im
**Entwicklerzugang** sowohl die Buildkennung
**„KI-Kostenschutz 1 | 2026-12-27“** als auch den gelben Hinweis
**„Kostenpflichtige KI-Analyse derzeit deaktiviert“** zu kontrollieren.
Er bestätigte mit **„sichtbar beides“**.

**Status:** Neuer Build sowie deaktivierte KI-Testfunktion nach
Betreiber-Sichtkontrolle in der geschützten Staging-App sichtbar.
Damit wurde **kein echter API-Aufruf oder Schlüssel-Funktionstest**
ausgeführt; die Wirksamkeit des neuen API-Schlüssels ist noch offen.
`STAGING_AI_SMOKE_TEST_ENABLED` bleibt deaktiviert, bis bewusst
freigeschaltet wird. Nächster Schritt: ein eigenes/freigegebenes,
unvertrauliches Testvideo von maximal **30 Sekunden und 30 MB**
für genau eine echte KI-Analyse auswählen. Für die beobachtbare
Szenenauswahl sollte es mehrere unterscheidbare Ansichten enthalten.


## Lizenzgeprüfte Stockvideo-Kandidaten für den ersten KI-Test (28.12.2026)

Der Betreiber hat um die Auswahl passender lizenzfrei nutzbarer
Videoaufnahmen statt eigener Aufnahmen gebeten. Die folgenden
drei Videoseiten und ihre **seitenspezifischen** Nutzungsbedingungen
wurden als frei nutzbar und bearbeitbar geprüft:

1. **Empfohlen für ersten KI-Test: Mixkit 4488 – „Hotel room
   with modern minimalist style“.** Laut Video-Seite
   **27 Sekunden**, **30 fps**, **7,17 MB**.
   Hotelzimmer-Kameraschwenk mit Bett und Fenster.
   Unter **Mixkit Stock Video Free License**,
   auch für kommerzielle / persönliche Projekte.
   https://mixkit.co/free-stock-video/hotel-room-with-modern-minimalist-style-4488/
2. **Alternativ: Mixkit 44405 – „Drone tour of a coast at
   sunset“.** Laut Video-Seite **28 Sekunden**,
   **50 fps**, **10,3 MB**, Strand, Palmen,
   Ferienhäuser und Berge aus der Luft.
   Ebenfalls **Mixkit Stock Video Free License**.
   https://mixkit.co/free-stock-video/drone-tour-of-a-coast-at-sunset-44405/
3. **Alternativ: Pexels 20387758 – „villa with pool in
   Montenegro“.** Laut Video-Seite **27 Sekunden**,
   **3840×2160**; nach Herunterladen ggf. auf maximal
   30 MB reduzieren. Als **Pexels Free** markiert.
   https://www.pexels.com/video/villa-with-pool-in-montenegro-20387758/
   Allgemeine Lizenz: https://www.pexels.com/license/

**Wichtige Lizenzunterscheidung:** „Kostenlos unter
Stockvideo-Lizenz nutzbar“ heißt **nicht** urheberrechtsfrei
oder automatisch Public Domain. Nur die jeweiligen
kostenlos lizenzierten Versionen herunterladen; nicht
Mixkit-„Restricted License“-/nur privat verfügbare
Videos als kommerziell frei bezeichnen. Keine
Markenunterstützung oder echte Bewerbung eines
konkreten abgebildeten Hotels suggerieren.
Keine Stockvideos als Rohdateien in GitHub einstellen.

**Gegenwärtige Grenze:** Der erste empfohlene Clip ist
ein **durchgehender Kameraschwenk**; damit testen wir
den Wunschabgleich und die Wahl von Zeitfenstern,
**aber noch nicht die Auswahl aus mehreren stark
unterschiedlichen Kameraeinstellungen oder harten Schnitten**.
Ein späteres zusammengesetztes 20–30-s-Video mit
3–4 unterschiedlichen lizenzierten Ansichten sollte
einen zweiten, aussagekräftigeren KI-Test bilden.

Die Medien wurden nur als Quellen **recherchiert**, nicht als
heruntergeladene und technisch überprüfte MP4-Dateien
bereitgestellt. Für den nächsten sicheren Schritt lädt
der Betreiber den gewählten Clip als MP4 herunter und
reicht ihn bei Bedarf zur Dateiprüfung ein. Die KI bleibt
zunächst deaktiviert; keine API-Kosten ausgelöst.


## Tatsächlich hochgeladene Mixkit-Test-MP4 technisch geprüft (28.12.2026)

Die Testdatei
`mixkit-hotel-room-with-modern-minimalist-style-4488-hd-ready.mp4`
wurde vom Betreiber tatsächlich bereitgestellt und lokal mit
`ffprobe`, `ffmpeg` und vier Bildstichproben kontrolliert.

**Verifizierte Mediendaten:**
- **7.513.347 Bytes** (ca. 7,51 MB) – unter der 30-MB-Grenze;
- **26,500 Sekunden** – unter der 30-s-Grenze;
- **1280 × 720 Pixel**, 16:9 (HD, **nicht Full HD**);
- H.264 Main Profile, `yuv420p`, **30 fps**, 795 Frames;
- **keine Audiospur**;
- SHA-256 der tatsächlich übermittelten Datei:
  `3bddd28e9ecc64b55cd676765743d62c442fd955cd422df293525729d246cc99`;
- vollständige FFmpeg-Dekodierung ohne Fehler.

Bildstichproben bei **2, 9, 16 und 24 Sekunden** zeigen ein
modernes Hotelzimmer mit Bett, Fenster und grafisch gemusterter
Wand. Die Kamerabewegung bietet über die Clipdauer nur eine
**geringe Motivvariation** und **keine deutlich unterschiedlichen
Szenen**. Das Video ist deshalb **für einen ersten technischen
KI-End-to-End-Smoke-Test geeignet**, aber **nicht** für die starke
Behauptung, dass VeloCut verschiedene Räume, Perspektiven und
härtere Schnitte zuverlässig auswählt. Nach dem Smoke-Test einen
zweiten Versuch mit 3–4 unterschiedlichen lizenzierten Ansichten
planen. Stockmaterial nicht als echte Empfehlung eines Hotels
ausgeben.

**Lizenzquelle:** Mixkit-Video 4488,
https://mixkit.co/free-stock-video/hotel-room-with-modern-minimalist-style-4488/
(Kostenlos nutzbare Stockvideo-Lizenz, nicht Public Domain).
Die MP4 selbst wurde **nicht in GitHub** abgelegt.

**Noch kein API-Aufruf:** `STAGING_AI_SMOKE_TEST_ENABLED` ist
nach dem zuletzt vom Betreiber bestätigten Stand weiterhin
in der Staging-App deaktiviert. Zum Start eines KI-Tests muss
der Betreiber den Schalter ausdrücklich aktivieren und
anschließend den geschützten Entwickler-Workflow bewusst
starten. Kein vorbereiteter Szenen-JSON-Bericht wird verwendet.


## KI-Smoke-Test-Schalter laut Betreiber gespeichert (28.12.2026)

Nach erfolgreicher technischer Prüfung der freigegebenen 26,5-s-Mixkit-Hotel-MP4 wurde der Betreiber angewiesen, in **Streamlit → Settings → Secrets** die Zeile `STAGING_AI_SMOKE_TEST_ENABLED = true` zu ergänzen und zu speichern. Er bestätigte den Schritt mit **„gespeichert“**.

**Status:** Aktivierung des booleschen Staging-Secrets **vom Betreiber gemeldet**, aber noch **nicht** durch Reboot und UI-Sichtkontrolle bestätigt. Entwickler- und Pilotpasswörter sowie `OPENAI_API_KEY` sollten unverändert bleiben. Der vorab geprüfte OpenAI-Projektausgabenrahmen beträgt 5 USD monatlich (Limit enforced, keine absolute Kostengarantie).

**Nächster Schritt:** App-Reboot; danach nur mit dem Entwicklerzugang prüfen, ob die Checkbox zur bewussten kostenpflichtigen KI-Testfreigabe erscheint. **Noch nicht** `🤖 Inhalt und Wunsch analysieren` drücken und keinen API-Aufruf auslösen. Keine Secrets im Repository speichern.


## Streamlit nach Aktivierung des KI-Smoke-Schalters neu gestartet (28.12.2026)

Nach der nutzerbestätigten Speicherung von `STAGING_AI_SMOKE_TEST_ENABLED = true` in den Streamlit-Secrets wurde der Betreiber angewiesen, die geschützte Staging-App neu zu starten. Er bestätigte den Neustart mit **„neu gestartet“**.

**Status:** Reboot vom Betreiber bestätigt. Die wirksame Freischaltung ist noch nicht durch eine UI-Sichtkontrolle nachgewiesen; bislang **kein kostenpflichtiger KI-Aufruf** gestartet. Nächster Schritt: im Entwicklerzugang prüfen, ob der zuvor sichtbare Hinweis zur deaktivierten KI entfällt und stattdessen die ausdrücklich zu aktivierende Checkbox zur API-Kostenfreigabe erscheint. Noch **keine Checkbox aktivieren** und den Analysebutton **nicht** anklicken. Die Pilotrolle bleibt vom KI-Analysezugang ausgeschlossen.


## KI-Kosten-Checkbox im Entwicklerzugang sichtbar (28.12.2026)

Nach Aktivierung des expliziten Secrets `STAGING_AI_SMOKE_TEST_ENABLED = true` und dem Reboot der geschützten Streamlit-Test-App wurde der Betreiber gebeten, im Entwicklerzugang die Checkbox zur einmaligen, kostenpflichtigen KI-Analyse zu überprüfen. Er antwortete **„sichtbra“** (als „sichtbar“ interpretiert).

**Status:** Checkbox für die bewusste Entwickler-KI-Freigabe nach Nutzerangabe sichtbar. Sie wurde noch nicht aktiviert; **kein KI-Analyseaufruf wurde durch diesen Schritt ausgelöst**. Die Pilotrolle bleibt vom KI-Analysepfad ausgeschlossen. Nächster Schritt: die bereits lokal überprüfte Mixkit-Hotel-MP4 (26,5 s, 7,51 MB) in der Entwickler-Test-App als einziges Video hochladen, zunächst nur den kostenfreien Preflight prüfen und die KI-Schaltfläche noch nicht drücken.


## Hotel-MP4 in Streamlit ohne KI-Kosten vorgeprüft (28.12.2026)

Nach bestätigter Sichtbarkeit der KI-Kosten-Checkbox im Entwicklerzugang wurde der Betreiber angewiesen, die bereits technisch separat geprüfte Mixkit-Hotel-MP4 als einziges Video hochzuladen und **„🔍 Video prüfen (ohne KI-Kosten)“** zu betätigen. Er bestätigte den Schritt mit **„geprüft“**.

**Status:** Kostenfreie Preflight-Bedienung laut Betreiber durchgeführt. Die konkreten vom Streamlit-Browser angezeigten Metadaten oder der genaue Erfolgstext wurden noch nicht als Screenshot geliefert; daher nicht als unabhängig verifizierter Streamlit-Metadatenvergleich interpretieren. Die separate lokale Untersuchung der 26,5-s-MP4 war bereits erfolgreich. Es wurde noch kein KI-Analysebutton betätigt.

**Nächster Schritt:** Eigene Anweisung für den echten KI-Lauf eingeben, z. B. „Erstelle ein kurzes Hochkant-Reel mit den schönsten Ansichten dieses modernen Hotelzimmers. Bevorzuge einen guten Überblick sowie Details von Bett und Fenster.“; `Interessante Stellen genauer untersuchen` **deaktiviert** lassen. Zusätzliche Kosten-Checkbox und KI-Analyseknopf bis zur bewussten Startfreigabe unberührt lassen.


## Erster realer KI-Aufruf im Zielverständnis gescheitert (28.12.2026)

**Tatsächlicher Browser-Screenshot des ersten KI-End-to-End-Smoke-Tests
im Entwicklerzugang:** Nach erfolgreichem Preflight der Mixkit-Hotel-MP4
erschienen **`Technisch geprüft: video-1: 26.5s`**, dann

> Fehler im Schritt „Nutzerwunsch verstehen“ (GoalParsingError).
> Bitte die Fehlermeldung oder die geschützten Serverlogs prüfen.

und

> Möglicherweise wurden bereits API-Anfragen berechnet.
> Bitte vorerst keine neue Analyse starten.

**Auswertung des tatsächlich eingesetzten Codes:** Die Funktion
`understand_user_goal()` in `user_goals.py` führt zunächst
`client.chat.completions.create(..., response_format={"type":"json_object"})`
aus, dekodiert die Antwort und validiert Stil, Tags und Wunschfelder.
**Alle** dabei auftretenden Fehler werden durch einen breiten
`except Exception` als `GoalParsingError` gekapselt.
Die Entwickleroberfläche zeigt **nur den äußeren Fehlertyp**;
deshalb lässt sich aus dem Screenshot allein **nicht unterscheiden**:
API-Fehler (z. B. Schlüssel-/Modell-/Berechtigungsproblem),
Netzwerk-/Timeoutproblem, ungültige JSON-Antwort,
fehlende Pflichtfelder, ungültige Tags oder andere lokale
Validierungsfehler.

**Bestätigt:** Fehler bei Phase Nutzerwunsch; noch keine
KI-Video-Szenenauswahl und kein fertiger Reel-Export.
**Nicht bestätigt:** Ob API-Request erfolgreich zugestellt,
berechnet oder abgewiesen wurde, und welche Ursache genau
vorliegt. Der einmalige Prozess-Gate-Startversuch wird vor
dem API-Call reserviert und bleibt nach Fehler belegt;
**keinen erneuten kostenpflichtigen Analyseversuch** bzw.
keinen App-Reboot zum Quota-Reset anweisen.

**Sicherster nächster Schritt ohne API-Kosten:**
Im OpenAI-API-Dashboard das Projekt **VeloCut KI-Test**
auswählen, unter **Logs** (ggf. zusätzlich Usage/Analytics)
den Zeitpunkt des einen Aufrufs prüfen.
Nur **Statuscode, Endpunkt, Modell und ggf. Fehlerkategorie**
übermitteln. **Keine vollständigen Prompt-/Response-Bodies,
API-Schlüssel, Header, persönliche IDs oder Sessiondaten**
in Chat oder GitHub posten. Falls der API-Request
erfolgreich war, lokal die Parser-/Schema-Validierung
und das Fehlerinstrumentarium untersuchen; falls
er abgewiesen wurde, Rechte/Modell-/Key-Zuordnung
gezielt prüfen. Erst nach Ursachenklärung und
erneuter ausdrücklicher Freigabe eventuell einen
weiteren KI-Aufruf starten.


## Usage-Dashboard nach KI-Fehler zeigt 0 Tokens (28.12.2026)

Der Betreiber öffnete nach dem ersten fehlgeschlagenen KI-Smoke-Test
das OpenAI-API-Analytics-**Nutzung**-Diagramm für den
**28. Dezember 2026** und teilte einen Screenshot mit.
Im sichtbaren Bereich wurde **„Gesamtzahl der Tokens: 0“**
angezeigt; sämtliche gezeigten Token-Zeitreihen lagen auf 0.

**Befund:** Im gewählten Analytics-Kontext wurden zu diesem
Zeitpunkt keine verarbeiteten Tokens **angezeigt**. Die Ansicht
beweist **nicht**, dass die Anfrage das richtige Projekt
erreichte oder nicht erreichte, und **nicht**, dass es
gar keine Kosten gab. Mögliche Erklärungen bleiben:
abgewiesene Anfrage, falscher Filter/Projektkontext,
Datenverzögerung oder ein vor der Modellverarbeitung
auftretender Fehler. Der äußerste
`GoalParsingError` verdeckt noch immer den echten
inneren Ausnahmetyp. **Keine Kausaldiagnose oder
neuen KI-Aufruf aus diesem Screenshot ableiten.**

Die aktuelle offizielle Hilfe unter
https://help.openai.com/de-de/articles/10478918-reviewing-api-usage-and-costs
bestätigt: Projektfilter, Zeitauswahl (UTC)
und verzögertes Erscheinen jüngster Nutzung
müssen beachtet werden. **Nächster kostenfreier
Schritt:** In **Analytics → Spend (Ausgaben)** des
Projekts `VeloCut KI-Test` den
28. Dezember 2026 und ggf. angebrachte Filter
prüfen. Keine geheimen Schlüssel oder Prompts
in Screenshots teilen, App nicht neu starten,
Prozess-Gate nicht zurücksetzen, nicht erneut
auf Analyse klicken.


## Spend-Dashboard zeigt 0 USD nach erstem KI-Fehler (28.12.2026)

Nach dem Screenshot mit 0 Tokens im Nutzung-Dashboard
hat der Betreiber auch die **Analysen → Ausgaben**
für den 28. Dezember 2026 gezeigt.
Dort ist **„Gesamtausgaben 0,00 $“** sichtbar,
der Graph liegt auf Null.

**Nur daraus belegbar:** Im gewählten Zeitraum,
API-Ausgaben-Kontext und zum Zeitpunkt des Screenshots
wurden **keine Kosten angezeigt**. Das ist keine
abschließende Abrechnungsbescheinigung:
mögliche Aktualisierungsverzögerungen oder
Filterkontext wurden nicht unabhängig ausgeschlossen.

**Fehler weiterhin offen:** Der zuvor aufgezeichnete
`GoalParsingError` tritt im Schritt
`Nutzerwunsch verstehen` auf. Die Funktion
`understand_user_goal` fängt API- und JSON-
Validierungsfehler als gemeinsame äußere Exception;
die Ursache lässt sich weder aus 0 Tokens noch 0 USD
ableiten. In der Analytics-Seitenleiste ist
**„API-Fehler“** sichtbar. Das ist die nächste
sichere Prüfung ohne erneuten API-Aufruf.
Der Betreiber soll die Ansicht für den
28. Dezember öffnen und nur einen anonymisierten
Status/Fehlertyp, keine Prompt-/Response-Inhalte,
Schlüssel oder IDs teilen. App nicht rebooten
und Analysebutton nicht erneut anklicken.


## Fehlender API-Fehlereintrag – sichere Diagnostik ergänzt (28.12.2026)

Nach einer ersten realen KI-Analyse trat in der Streamlit-App
`GoalParsingError` im Schritt `Nutzerwunsch verstehen` auf,
und in den Projekt-Dashboards zu **Usage**, **Spend**
und **API-Fehler** wurden nach Betreiberangaben
**0 Tokens**, **0,00 USD** und **kein API-Fehlereintrag**
angezeigt. Der Betreiber vermutete, dass der neue
API-Key nicht korrekt mit Streamlit verknüpft sei.

**Einschätzung:** Ein API-Verknüpfungs- oder Berechtigungsproblem
ist plausibel, aber **nicht bewiesen**. Der Code erreichte
`understand_user_goal()`, das API-Ausnahmen **und** lokale
JSON-/Schemafehler als `GoalParsingError` kapselt.
Null Dashboard-Werte können durch Projekt-/Zeitfilter,
Anzeigeverzögerung oder abgewiesene/gar nicht
beim Modell angekommene Requests entstehen.
Dass VeloCut *gar nichts getan* habe, stimmt nicht:
Die lokale Video-Vorprüfung war erfolgreich.

**Korrektur (ohne API-Aufruf):**
- Neues `ai_error_diagnostics.py` sucht die ursprüngliche
  Python-Ausnahme über `__cause__` und zeigt nur eine
  **kontrollierte Fehlermeldung** mit HTTP-Status/Kategorie
  (z. B. 401 falscher Key, 403 fehlende Berechtigung,
  429 Ausgaben-/Kontingentlimit) oder eine separate
  **JSON-/Schemafehlerkategorie**.
- Die **rohen OpenAI-Fehlermeldungen, HTTP-Bodies,
  Konto-/Request-IDs und Prompts** werden nicht
  in der Benutzeroberfläche ausgegeben.
- `staging_app.py` behandelt `GoalParsingError`
  ausdrücklich, statt nur den äußeren Fehlertyp
  zu zeigen. Der Fehlertext weist darauf hin,
  den einmaligen Analyseversuch nicht durch
  einen Neustart unbemerkt zurückzusetzen.
- Ergänzt: `tests/test_ai_error_diagnostics.py`
  prüft verschiedene Statuscodes, typische
  JSON-/Schemafehler, unbekannte Ausnahmen
  und die Nichtweitergabe von Geheimnissen.
- **Unverändert:** Zugangssperre,
  `STAGING_AI_SMOKE_TEST_ENABLED`, Entwickler-
  und Pilotrollen, die 30-s-/30-MB-Grenzen,
  Max-Retries 0 und die pro Serverprozess
  einmalig reservierte KI-Nutzung. `main`
  und Stripe bleiben unberührt.
- Kein neuer kostenpflichtiger OpenAI-Aufruf.

**Wichtig:** Die Ursache des **bereits gescheiterten**
Aufrufs kann durch dieses Update **nicht nachträglich**
rekonstruiert werden; die alte Ausnahme wurde nicht
gespeichert. Erst ein späterer **separat bewusst
freigegebener** Testaufruf könnte mit der neuen
sicheren Diagnostik einen eindeutigen HTTP-Status
oder Schemafehler sichtbar machen.

**Nächster Schritt:** Automatisierte Offline-Tests
prüfen. Das Deployment der neuen Testversion
setzt gegebenenfalls den **prozesslokalen Einmal-
Versuchszähler** zurück. Deshalb **keine Analyse
direkt nach dem Deployment** starten und den
Test-Schalter zur Sicherheit bis zur neuen
ausdrücklichen Testfreigabe deaktivieren.


### CI-Abnahme der datensparsamen Fehlerdiagnose (28.12.2026)

Die nachträgliche Entwickler-Korrektur
[Commit `6c3a9dae`](https://github.com/xElisao/ReelApp/commit/6c3a9dae29155450da245e568afb404e53d701c5)
wurde in
[GitHub Actions `52288538221`](https://github.com/xElisao/ReelApp/actions/runs/52288538221)
**erfolgreich geprüft**:

- **239 von 239 Offline-Unit-Tests erfolgreich.**
- Staging-Abhängigkeitschecks Python 3.12 und 3.13 erfolgreich.
- Sechs neue Diagnose-Tests unterscheiden HTTP-Statuscodes,
  kaputte JSON-Strukturen und unbekannte Fehler;
  Tests prüfen, dass geheime Prompt- und API-Fehlertexte
  **nicht** in UI-Diagnosen gelangen.
- Keine OpenAI-API-Anfragen von CI oder diesem Update.
- **Noch offen:** Nach Deployment die Buildkennung
  `KI-Fehlerdiagnose 1 | 2026-12-28` im
  Entwicklerzugang sichtbar prüfen. **Keine
  neue Analyse starten**, bis der Betreiber diese
  Version bestätigt und ein weiterer, ausdrücklich
  akzeptierter begrenzter KI-Test geplant ist.
- **Hinweis:** Der neue Code kann den früheren
  `GoalParsingError` nicht rückwirkend klassifizieren.


## Neue KI-Fehlerdiagnose im Entwicklerzugang sichtbar (28.12.2026)

Nach erfolgreicher CI-Abnahme der neuen Fehlerdiagnose (239/239 Tests) und deren Deployment wurde der Betreiber angewiesen, die privat geschützte Streamlit-App im Entwicklerzugang neu zu laden und die Buildkennung **`KI-Fehlerdiagnose 1 | 2026-12-28`** zu kontrollieren. Die Rückmeldung war **„sichtbar“**.

**Status:** Neue Staging-Version vom Betreiber im Browser bestätigt. Der konkrete Fehler des ersten KI-Aufrufs bleibt ungeklärt, weil die alte Ausnahme nicht aufgezeichnet wurde. Ein erneuter Analyseaufruf wurde im Rahmen dieser Sichtprüfung nicht ausgeführt. Da Deployments Prozesszustände zurücksetzen können, ist die prozesslokale Einmalversuchssperre nicht als fortbestehend zu bewerten.

**Sichere nächste Vorbereitung:** Kontrollieren, ob die bisher verwendete Mixkit-Hotel-MP4 (26,5 s) nach dem Reload weiterhin als einziges Video geladen ist. Falls nicht, dieselbe Originaldatei erneut hochladen und ausschließlich `🔍 Video prüfen (ohne KI-Kosten)` ausführen. Die Zusatz-Detailanalyse bleibt ausgeschaltet. Erst nach dieser Kontrolle und klarer, bewusster Freigabe darf **höchstens ein** weiterer KI-Test zur Fehlerdiagnose ausgelöst werden. API-Kosten, Ergebnis und sichere technische Fehlerkategorie anschließend dokumentieren; keine Zugangsdaten speichern.


## Hotelvideo für zweiten Diagnoseversuch vorbereitet (28.12.2026)

Nach manueller Bestätigung der neuen, im Entwicklerzugang sichtbaren
Fehlerdiagnose und Aufforderung, die ursprüngliche Mixkit-Hotel-MP4
(26,5 s) erneut zu laden bzw. beizubehalten und nur den kostenlosen
Preflight auszuführen, meldete der Betreiber **„bereit“**.

**Status:** Hochgeladenes Hotelvideo und Bereitschaft für einen
zweiten, bewusst gestarteten, begrenzten KI-Diagnoseversuch
**vom Betreiber gemeldet**. Noch keine neuen Nutzungs- oder
Ergebniswerte und kein zweiter API-Aufruf bestätigt.

**Anweisung zum zweiten Versuch:** ursprünglichen Hotelwunsch
prüfen, die zusätzliche Detailanalyse deaktiviert lassen,
die API-Kostenbestätigung nur bewusst aktivieren und
`🤖 Inhalt und Wunsch analysieren` **genau einmal** betätigen.
Bei erneutem Fehler den von `ai_error_diagnostics.py` sicher
formulierten Status bzw. die Fehlerkategorie dokumentieren;
**keinen direkten dritten Versuch, keinen Reboot**.
Weiter gilt das vom Betreiber kontrollierte API-Projektlimit
von 5 USD/Monat, ohne Garantie einer absoluten Kostenobergrenze.
Keine Passwörter oder API-Schlüssel dokumentieren.


## Zweiter echter KI-Versuch: JSON-Zielschema fehlgeschlagen (28.12.2026)

**Tatsächlich übermittelter Screenshot vom zweiten realen Versuch**
mit der Mixkit-Hotel-MP4 (26,5 s):

> KI-Fehler im Schritt Nutzerwunsch verstehen:
> KI-Antwort konnte nicht als erwartetes JSON verarbeitet werden.
> Moeglicherweise fehlen Felder oder erlaubte Tags.

Darunter war die **bereits belegte Einmalversuchssperre** sichtbar.
Somit gab es **auch beim zweiten echten Versuch keinen
fertigen KI-Analysebericht und keinen Szenen-/Reel-Export**.
Anders als beim ersten Versuch klassifiziert die neue
UI-Diagnose die ursprüngliche Ausnahme als **lokalen
JSON-/Schema-/Validierungsfehler**, nicht als HTTP-401-/403-/429-Status.

**Wichtig:** Diese Kategorie beweist nicht, ob die
Modellantwort ungültiges JSON war, ein Feld fehlte
oder ein Tag/Style außerhalb des erlaubten Vokabulars
lag. Der Inhalt wurde aus Datenschutzgründen nicht
geloggt. Auch eine erfolgreiche tatsächliche
API-Abrechnung wird nicht behauptet, denn es liegen
noch keine Usage-Zahlen für diesen zweiten Versuch vor.
Ein falsch verknüpfter API-Schlüssel ist nach diesem
Befund **nicht die naheliegendste** Erklärung, bleibt
aber ohne Live-Prüfung theoretisch offen.

### Technische Korrektur – ohne weitere API-Anfragen

Die bisherige Chat-Completions-Integration nutzte
`response_format={"type":"json_object"}`.
Laut offizieller OpenAI-Dokumentation stellt
**JSON mode nur gültiges JSON, aber keine Einhaltung
eines konkreten Schemas** sicher.
`gpt-4o-mini` unterstützt dagegen
`response_format={"type":"json_schema",
"json_schema":{..."strict":true}}`.
Quelle:
https://developers.openai.com/api/docs/guides/structured-outputs

- `user_goals.py`: verbindliches Schema mit
  genau den sechs erwarteten Schlüsseln
  (`style`, `focus_tags`, `required_tags`,
  `excluded_tags`, `deemphasized_tags`,
  `uncheckable_requests`), verpflichtenden Feldern
  und Enum für erlaubte Stile und Tags.
  Danach bleibt die lokale Validierung bestehen;
  eine unbekannte Modellantwort darf keine
  Szene erfinden. **Keine Wiederholung** bei
  ungültiger Antwort.
- `content_understanding.py`: sichtbare
  Hotelzimmer-Merkmale `interior`,
  `bedroom`, `bed`, `window` ergänzt.
  Diese Worte sind **keine Aussage**, dass
  eine Aufnahme nachweislich in einem echten
  Hotel gemacht wurde. Es müssen echte Bilder
  für die Motive vorliegen.
- `user_goals.py`: deutsche
  Hotelzimmer-/Bett-/Fenster-Wünsche lassen
  sich nun auf diese belegbaren Motive abbilden,
  falls das Modell sie als Fokus übersieht.
- `staging_app.py`: verständliche deutsche
  Motivbezeichnungen und Buildkennung
  `KI-Zielformat 1 | 2026-12-28`.
- Neue Offline-Regressionen mit simulierten
  Hotel-Zielantworten und Bildklassifikation
  prüfen: exaktes Schema, die vier neuen
  Tags, echte Szenenbelege, Ablehnung
  erfundener Tags, keine versteckten
  API-Retries.
- **Unverändert:** privater Streamlit-Zugang,
  kostenpflichtige KI nur im Entwicklerzugang,
  aktiver Feature-Schalter, einmaliger
  Analyseversuch je Prozess, 30-s-/30-MB-
  Grenzen, keine Detailanalyse und
  `max_retries=0`. Kein Eingriff in
  öffentliches `main`, Stripe, Kundendaten.

**Noch zu klären:** Die echte API-Antwort auf
`JSON schema` wird erst beim nächsten bewusst
genehmigten API-Test nachgewiesen.
Auch mit strikten Schemata bleiben technische
API-Fehler, Refusals, fehlende Bildbelege,
ungültige Wertbereiche und FFmpeg-Fehler möglich;
der Fix ist **kein Beweis eines erfolgreichen
KI-End-to-End-Reel-Exports**. Vor einem weiteren
kostenpflichtigen Versuch Dashboard und Freigabe prüfen.


### Auch das Bildbeobachtungs-JSON strukturiert (28.12.2026)

Um nach einem erfolgreich interpretierten Nutzerwunsch nicht
beim **nächsten** Chat-Completions-JSON erneut zu scheitern,
wird auch `content_understanding.observe_window()` von
`json_object` auf **`json_schema` mit `strict=True`**
umgestellt. Das Schema erzwingt die sieben Felder
`categories`, `visual_tags`, `summary`,
`evidence`, `impact`, `technical_quality`
und `prominence`, einschließlich Enum der erlaubten
Nischen und Tags. `prominence` ist nun ein Array aus
expliziten `{tag, strength}`-Paaren statt eines
frei benannten Objekts; alte Offline-Reports und
vorherige Unit-Mocks im Dict-Format werden vom lokalen
Parser weiterhin akzeptiert. Lokal kontrollieren wir
unverändert, ob ein dominantes Motiv wirklich unter
`visual_tags` vorkam, und verweigern ungültige,
erfundene oder doppelte Einträge.

Der neue Schema-Aufbau ist bewusst **einzelbildbasiert**,
nicht kontinuierliche Video-/Sprachverarbeitung.
Die neuen Offline-Tests validieren beides:
- exakte Schema-Feldmengen und erlaubte Werte;
- Hotel-Mockantwort mit Bildbeleg, sichtbarem Bett
  und Fenster inklusive Bilddominanz;
- Ablehnung einer behaupteten Fensterdominanz,
  wenn das Fenster nicht visuell erkannt wurde;
- keine automatischen zusätzlichen API-Aufrufe.

**Keine Live-API-Anfrage im Implementierungsprozess.**
Auch dieses Schema benötigt erst einen bewusst
genehmigten begrenzten Praxistest. Bisherige
Berechtigungen, kostenpflichtige Einmalversuchssperre,
privater Streamlit-Zugang und `main` bleiben unberührt.


### Vollständige CI-Abnahme der strikten KI-Antwortschemata (28.12.2026)

Nach Behebung eines von GitHub Actions beim ersten Commit entdeckten
Syntaxfehlers in der neuen Hotel-Prompt-Formulierung und der
zusätzlichen Absicherung der Bildbeobachtungsantworten bestanden
die endgültigen CI-Prüfungen auf
[Commit `aa21c1ee`](https://github.com/xElisao/ReelApp/commit/aa21c1eed4e810fefd32b5762696b39bc9817c28)
im [Workflow `52290941939`](https://github.com/xElisao/ReelApp/actions/runs/52290941939)
vollständig:

- **249 von 249 Offline-Tests bestanden.**
- **Python 3.12 und 3.13:** sämtliche
  Staging-Abhängigkeitschecks bestanden.
- Mock-Tests decken das strikte Zielschema
  und strikte Bildbeobachtungsschema ab,
  inklusive Hotelzimmer-/Bett-/Fensterwunsch,
  erkennbaren Bildmotiven, ungültigen Tags,
  zurückgewiesenen Halluzinationen und
  **ohne automatische API-Wiederholungen**.
- **Kein kostenpflichtiger OpenAI-Aufruf**
  durch die Implementierung oder Tests.
- Die neue Buildkennung ist
  **`KI-Zielformat 1 | 2026-12-28`**.
- **Manuelle Sichtprüfung dieses Builds im
  geschützten Entwicklerzugang noch offen.**
  Vor einem dritten begrenzten KI-Praxistest
  zuerst diese Buildkennung kontrollieren.
  Die prozesslokale Einmalversuchssperre
  kann durch das Deployment zurückgesetzt
  worden sein, weshalb der bestehende
  Feature-Schalter nicht als neues
  Testeinverständnis gilt. Es wird
  **noch kein weiterer KI-Aufruf angeordnet**.


## Neues KI-Zielformat in der Test-App sichtbar (28.12.2026)

Nach erfolgreicher CI-Abnahme der strikten JSON-Schemata (249/249 Tests) wurde der Betreiber gebeten, die geschützte Streamlit-Test-App im Entwicklerzugang neu zu laden und die Buildkennung **`KI-Zielformat 1 | 2026-12-28`** zu kontrollieren. Er antwortete **„sichtbar“**.

**Status:** Neue Version in der bereitgestellten Test-App vom Betreiber gesehen. Eine erfolgreiche echte OpenAI-Anfrage oder ein vollständiger KI-Reel-Export wird damit **nicht** bestätigt. Der zweite kostenpflichtig möglicherweise relevante Versuch war zuvor beim Parsen der KI-Antwort gescheitert. Durch Deployment/Reboot kann die prozesslokale Einmalversuchssperre zurückgesetzt sein. Vor einem dritten Versuch **keinen Analysebutton betätigen**; zunächst API-Analytics **Ausgaben** im Projekt `VeloCut KI-Test` für den 28.12.2026 sowie das verbleibende monatliche Projektlimit prüfen, da die alten 0-USD-Anzeigen vor dem zweiten Aufruf erhoben wurden. Anschließend erst bewusst und einmalig freigeben, falls Budget und Voraussetzungen weiter passen. Keine Zugangsdaten speichern.


## API-Ausgaben auch nach zweitem Diagnoseversuch bei 0 USD angezeigt (28.12.2026)

Nach erfolgreicher CI-Prüfung (249/249) und der im Entwicklerzugang sichtbaren Version `KI-Zielformat 1 | 2026-12-28` wurde der Betreiber ausdrücklich gebeten, die **API-Projektausgaben für den 28.12.2026 nach dem zweiten fehlgeschlagenen KI-Diagnoseversuch** erneut zu prüfen. Er antwortete **„ausgaben sind auf 0 ja“**. Dies dokumentiert **0,00 USD im aktuell ausgewählten Analytics-Kontext laut Betreiber**, nicht endgültig null abgerechnete Kosten. Projekt-/Zeitraumfilter, verzögerte Anzeige und Betragsrundung bleiben mögliche Einschränkungen. Der zuvor eingerichtete durchgesetzte Projekt- und Schlüsselrahmen beträgt nach letzter Betreiberprüfung jeweils 5 USD monatlich.

**Nächster vorbereitender Schritt ohne API-Kosten:** Die bereits technisch geprüfte Mixkit-Hotel-MP4 (26,5 s, etwa 7,51 MB) im aktualisierten Entwicklerzugang als **einziges** Originalvideo auswählen und ausschließlich `🔍 Video prüfen (ohne KI-Kosten)` ausführen. Nach einem Deployment kann ein Upload verloren gegangen sein. Der Textwunsch und die Zusatz-Detailanalyse müssen vor einem später ausdrücklich freigegebenen dritten KI-Versuch überprüft werden. **Noch keinen neuen Analyseaufruf durchführen**, da auch ein einzelner dritter Versuch API-Ausgaben auslösen kann. Keine Schlüssel oder Medien im Repository gespeichert.


## Hotelvideo für dritten KI-Schema-Test bereit (28.12.2026)

Nach Bestätigung der Version `KI-Zielformat 1 | 2026-12-28`, 249/249 bestandenen Offline-Tests sowie der Betreiberangabe, im OpenAI-Projekt weiterhin 0,00 USD Ausgaben zu sehen, wurde die Person aufgefordert, die geprüfte Mixkit-Hotel-MP4 (26,5 s) als einziges Video auszuwählen und ausschließlich den lokalen kostenlosen Video-Preflight auszuführen. Antwort: **„bereit“**.

**Status:** Vorbereiteter Originalvideo-Upload laut Betreiber; noch keine dritte Analyse und keine neue API-Abrechnung bestätigt. Der bereits bekannte Hotelwunsch soll vor der bewussten kostenpflichtigen Freigabe auf Vorhandensein geprüft werden; der zusätzliche KI-Detaildurchlauf muss deaktiviert bleiben. Der dritte Aufruf kann geringe API-Kosten erzeugen. Das vorab eingerichtete Projekt-/Key-Limit von jeweils 5 USD monatlich bleibt bestehen, ist aber keine mathematisch garantierte Obergrenze.

**Nächster Versuch:** Genau einmalige bewusste Entwickler-KI-Analyse mit der aktuellen Schema-Version; bei Fehler kein wiederholtes Klicken/Neustart. Bei Erfolg den Report lokal herunterladen und die Szenenqualität anschließend ohne weitere API-Aufrufe prüfen. Weder Geheimnisse noch Originalvideo in GitHub speichern.


## Dritter KI-Versuch: erfolgreiche echte Szenenanalyse (28.12.2026)

**Erstmals erfolgreiche echte KI-Szenenauswahl im Entwicklerzugang.**
Nach Korrektur der strikten JSON-Schemata in
`KI-Zielformat 1 | 2026-12-28` berichtete der Betreiber
den dritten bewussten kostenpflichtigen KI-Smoke-Test
mit der bereits geprüften **Mixkit-Hotel-MP4 4488**
(26,5 s; 1280 × 720; 7,51 MB) und lieferte drei
Screenshots der Staging-App als Beleg.

In der App erschien:
- `Technisch geprüft: video-1: 26.5s`
- **„Analyse abgeschlossen; Ergebnis ist gespeichert.“**
- Ausgewerteter Nutzerwunsch:
  **„Erstelle ein kurzes Hochkant-Reel mit den schönsten
  Ansichten dieses modernen Hotelzimmers. Bevorzuge einen
  guten Überblick sowie Details von Bett und Fenster.“**
- Erkannte Kategorie: `general`.
- Verstandene sichtbare Fokustags:
  **Schlafzimmer, Innenräume, Betten, Fenster**.
- Transparenter Hinweis: „guter Überblick über das Zimmer“
  anhand einzelner Standbilder nicht sicher prüfbar.

**Vom Modell anhand tatsächlicher Videostichproben
vorgeschlagene Ausschnitte:**
1. `video-1`, **18,00–26,00 s**,
   **76,7/100** (interner Rangwert):
   modernes Schlafzimmer mit Bett, geometrischer
   grüner/schwarzer Wandgestaltung und Fenster.
2. `video-1`, **6,00–14,00 s**,
   **67,0/100**: Bett mit schwarzer Bettdecke,
   gemustertem Kopfteil und Fenster.

Beide Szenen enthalten bildbelegte Tags
`bed, bedroom, interior, window` mit
geschätzter mittlerer Bilddominanz des
Hauptmotivs **3,7/5**. Der Betreiber bestätigte,
dass in der App **abspielbare Vorschauen** sichtbar
sind. Im Analysebereich ist
**„JSON-Ergebnis herunterladen“** vorhanden.

**Wichtigste Einordnung:** Dies ist die erste
**nachweisbar vollständige KI-Analyse** vom
Originalvideo über die Textzielinterpretation
bis zu zwei automatisch priorisierten und
belegten Zeitfenstern mit Vorschau.
**Noch nicht nachgewiesen** ist ein aus diesen
KI-Zeiten gerenderter und heruntergeladener
Reel-MP4-Export. Die gewählten Ausschnitte
stammen aus derselben kontinuierlichen
Hotelzimmer-Kamerafahrt und sind noch kein
belastbarer Test für mehrere verschiedene
Aufnahmeperspektiven, Bewegungen oder
harter Schnittgrenzen. KI-Scores sind
unkalibrierte interne Rangwerte.
**API-Abrechnung dieses dritten Versuchs
noch nicht überprüft**; zuvor waren
0 USD im Usage-/Spend-Kontext sichtbar.

**Nächster Schritt:** Der Betreiber lädt
**jetzt zunächst das echte KI-Analyse-JSON**
lokal über `JSON-Ergebnis herunterladen`
herunter und kann es auf Wunsch zur
technischen Prüfung im Chat bereitstellen.
Ab diesem Moment sind erneute bezahlte
Analysen unnötig: Vorschaurendern und
Reel-Export laufen lokal per FFmpeg.
Originalvideo und JSON nicht in GitHub
einchecken; keine API-Secrets in Berichten.
Danach mit den beiden KI-Szenen einen
9:16-Reel-Export erstellen und das fertige
Video auf Schnittqualität prüfen.


## Erstes echtes KI-Analyse-JSON vom Betreiber empfangen und geprüft (28.12.2026)

Nach dem nachgewiesenen erfolgreichen dritten KI-Durchlauf
hat der Betreiber das **tatsächlich heruntergeladene**
`velocut_analysis (2).json` im Chat bereitgestellt.
Es wurde lokal eingelesen und inhaltlich strukturell
geprüft, **ohne neue OpenAI-API-Anfrage**.
Es umfasst **6.102 Bytes** und hat SHA-256
`8c2c21a3ff850f7d8df5b5a568646d0bafef8ae9c930e10c85471d246b3ff93b`.
Dies ist ein **technischer Dateifingerabdruck**;
der Rohbericht wird nicht in GitHub eingecheckt.

**Bestätigte Berichtsinhalte:**
- `mode = cached_static_frame_visual_observations_no_audio`
- `video_count = 1`, `analyzed_windows = 5`,
  `extracted_frame_counts.video-1 = 53`.
- Textwunsch: kurzes Hochkant-Reel mit schönen Ansichten
  eines modernen Hotelzimmers, Überblick, Bett und Fenster.
  Zielstil `scenic`, Tags `bedroom, interior, bed, window`.
- Kategorie `general`; keine harten Bildwechsel erkannt.
- Fünf beobachtete Zeitfenster; zwei finale Empfehlungen:
  1. `video-1: 18.00–26.00` s, Score `76.7`;
  2. `video-1: 6.00–14.00` s, Score `66.95`.
- Beide Zeitfenster je **8,00 s**, überschneidungsfrei,
  innerhalb der separat geprüften 26,5-s-Mixkit-MP4.
  Alle empfohlenen Zeitfenster stimmen exakt mit
  einem beobachteten Zeitfenster überein.
- Intern verifizierte Bild-Tags `bed, bedroom, interior, window`;
  „guter Überblick über das Zimmer“ explizit nur
  eingeschränkt durch Standbilder belegbar.

**Technisch gültig und zur weiteren Bearbeitung geeignet.**
Die Reihenfolge im KI-Ranking ist **nicht chronologisch**:
das am höchsten bewertete späte Zeitfenster
`18–26` steht vor `6–14`. Weil beide aus
demselben fortlaufenden Kameraschwenk stammen,
soll beim nächsten Reel-Export als erstes
**„Reihenfolge der Clips im Reel → Chronologisch“**
gewählt werden (`6–14` vor `18–26`).
Dies vermeidet einen offensichtlichen Rücksprung
innerhalb derselben Kamerafahrt, ohne die vom
Modell vorgeschlagenen Zeitfenster zu verändern.

**Noch nicht abgeschlossen:** Tatsächlich gerenderte
End-MP4 aus den KI-Szenen, Wiedergabeprüfung, Länge,
1080×1920-Ausgabe aus dem echten 1280×720-Original,
Ton- und Schnittqualität. Aus 720p-Quellmaterial
entstehen dabei keine neuen 1080p-Details.
Keine zweite KI-Analyse erforderlich:
der folgende Export kann mit FFmpeg erfolgen.


## Erster fertiger Reel-Export aus echter KI-Szenenauswahl verifiziert (28.12.2026)

**Meilenstein: vollständiger technischer KI-End-to-End-Prozess**
Original-MP4 → eigener Textwunsch → KI-Szenenanalyse →
automatisch priorisierte Zeitfenster → zwei Vorschauen →
**fertiges MP4-Reel aus dem Originalvideo**, vom Betreiber
erstellt und anschließend im Chat bereitgestellt.

Geprüfte Benutzerdatei:
`velocut_test_reel_9x16_blur_mute_cut_social_1080p_original (1).mp4`.

**Tatsächlich verifizierte Dateidaten** (FFprobe,
vollständige FFmpeg-Dekodierung ohne Fehler):
- MP4-Container, **H.264**, **1080 × 1920** (9:16);
- **16,000 Sekunden**, **24 fps**, **384 Frames**;
- **1.155.372 Bytes** (ca. 1,16 MB);
- **keine Audiospur**;
- SHA-256:
  `ee544118ab9dd3cf4b8e42bd898768810daa4b5ae14fb5201645f82042bb29f1`.

**Szenenabgleich anhand der tatsächlich gespeicherten
KI-Analyse-JSON und Bildvergleich mit dem echten
Mixkit-Originalvideo**:
- Reel `0–8 s` entspricht dem Quellvideo **6–14 s**;
- Reel `8–16 s` entspricht dem Quellvideo **18–26 s**.
- Die Übereinstimmung wurde an mehreren Zeitpunkten
  mit Framevergleich Original ↔ mittlere Reel-Bildebene
  bestätigt (u. a. Reel 2/4/10/12 s auf Original
  8/10/20/22 s; geringe mittlere Pixeldifferenz).
- Beide KI-Vorschläge wurden damit **tatsächlich verwendet**,
  **chronologisch** statt in KI-Rangfolge exportiert;
  keinerlei Szenenzeitfenster frei erfunden.
- Szenen mit **direktem Schnitt um Sekunde 8**,
  ohne Überblendung.
- Mitte: das gesamte 16:9-Hotelzimmer-Bild,
  oben/unten: weichgezeichneter vertikaler
  Hintergrund; kein sichtbarer schwarzer Balken
  bei den geprüften Bildstichproben.
- Das Quellvideo liegt nur in **1280×720** vor;
  die fertigen 1080×1920 sind eine
  **Exportauflösung, keine echte Full-HD-Detailquelle**.
- Im getesteten Export sind keine Musik,
  Titel oder CTA-Texte eingeblendet. Das ist
  erwartungsgemäß die gewählte Minimalvariante.

**Qualitätsbefund und Grenzen:**
- Der erste echte KI→Reel-Workflow ist
  technisch bestanden, inklusive Export
  und Dateiwiedergabe. Er wurde jedoch
  **im Entwicklerzugang mit Anleitung**
  durchgeführt, also noch **kein Test
  vollständig autonomer Endnutzerbedienung**.
- Beide ausgewählten Teile zeigen
  **dasselbe moderne Zimmer und Bett**
  während eines einzigen langsamen
  Kameraschwenks. Der Übergang
  etwa bei Sekunde 8 kann deshalb
  als **kleiner Bildsprung** statt
  neuer interessanter Perspektive wirken.
  Die KI hat die Szene inhaltlich
  passend identifiziert, aber
  **visuelle Vielfalt und Dramaturgie
  sind damit noch nicht bewiesen**.
- Ein eigenständig als Marketing-Reel
  überzeugender Endschnitt mit Musik,
  attraktivem Titel und unterschiedlichen
  Einstellungen bleibt ein späterer
  Qualitäts-Test. Die interne KI-Rangwertung
  ist keine unabhängig kalibrierte
  Qualitätskennzahl.
- Die **konkreten API-Kosten des erfolgreichen
  dritten Versuchs wurden noch nicht nachträglich
  aus dem Usage-Dashboard verifiziert**.
  Der fertig gerenderte FFmpeg-Reel selbst
  benötigt **keinen neuen KI-Aufruf**.
- **Roh-Stockvideo, Endreel und echte Analyse-JSON
  wurden ausschließlich lokal geprüft und
  nicht ins GitHub-Repository geladen**;
  keine persönlichen Secrets oder Zugangsdaten.

**Nächster sinnvoller Test ohne neue KI-API-Kosten:**
In der geschützten App aus dem gespeicherten
Analysebericht eine zweite Variante mit
eingeblendetem Eröffnungstitel/Schlusszeile
und ggf. weicher 0,5-s-Überblendung rendern,
die erste Minimalversion als Vergleich aufheben.
Danach den Prozess mit mehreren **inhaltlich
verschiedenen**, lizenzierten Originalclips
validieren, statt aus diesem Einzelkameraschwenk
professionelle KI-Schnittqualität abzuleiten.
