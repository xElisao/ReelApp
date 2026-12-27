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
