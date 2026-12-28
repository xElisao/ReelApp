# Phase 30 – Hotel-Demo mit manuell vorbereiteten Zeitfenstern

**Stand:** 25.12.2026 · Original-MP4 inzwischen real geprüft · ausschließlich geschützter Entwicklungsbranch
`feature/velocut-2-video-analysis`; keine Veränderungen an `main`, Stripe oder der KI-API.

## Quelle und Lizenz

- Pexels-Video ID **5498751** – „Stylish hotel room featuring modern decor and elegant furnishings“
- Originalseite: https://www.pexels.com/video/view-of-a-hotel-room-5498751/
- Von Pexels angegebene Länge: **0:09**, 25 fps, Originalformat 16:9.
- Pexels-Lizenz: https://www.pexels.com/license/
- Pexels erlaubt grundsätzlich kostenlose Bearbeitung/Nutzung,
  auch kommerziell; keine Behauptung, dass ein Hotel oder eine Marke
  VeloCut unterstützt. Kein Weiterverkauf des unveränderten
  Rohmaterials, keine Einbindung in eigene Markenzeichen.
  Weitere Rechte (z. B. Marken/Gebäude) ggf. gesondert beachten.
- **Die Pexels-MP4 wurde nicht in GitHub eingebunden.**
  Sie war im Arbeitsumfeld nicht direkt herunterladbar.
  Der Betreiber muss sie von der Originalseite selbst beziehen.

## Technische Vorbereitung (ohne OpenAI)

Datei: `demo/hotel_pexels_5498751.json`

Der Bericht ist **ausdrücklich keine KI-Analyse**. Die beiden
Zeitfenster wurden manuell nur für die Bedienungsprobe definiert:

| Szene | Zeitfenster | Länge |
|---|---|---|
| Hotelzimmer-Ausschnitt 1 | 0,30–3,10 s | 2,80 s |
| Hotelzimmer-Ausschnitt 2 | 4,80–7,60 s | 2,80 s |

Die Szenenbezeichnungen wurden nach Sichtprüfung der echten MP4 präzisiert: Szene 1 zeigt den Blick durch den Eingang auf das Bett; Szene 2 zeigt Bett und Fenster im Kameraschwenk.
Es wurden weder KI-Bewertungen noch Szenenqualitäts-Scores erfunden.
Die Szenen können ähnlich aussehen – bei einem einzigen
neunsekündigen Kameraclip wäre das erwartbar.
Die Demo misst damit **nicht** die Qualität der KI-Szenenauswahl
und ersetzt **keinen** späteren Test mit echtem 20–60-Sekunden-Material
eines kleinen Hotels oder einer Pension.

Das JSON enthält `mode="manual_demo_time_windows_no_ai"`.
Die neue UI erkennt diesen Modus und kennzeichnet Vorschau,
Zeitfenster und Hinweise als **manuell**, nicht als KI-Auswahl.
Andere bereits vorhandene Analyseberichte bleiben unverändert.

## Validierung und Grenzen

- JSON-Datei syntaktisch und hinsichtlich `video-1`-Zuordnung,
  Clipzahl, Reihenfolge, Dauer und Score-Abwesenheit geprüft.
- Lokaler FFmpeg-Smoke-Test mit einem **künstlichen** 9-Sekunden-
  H.264-Video: beide 2,8-Sekunden-Ausschnitte korrekt
  erzeugt und vollständig dekodiert.
- Regressionstests prüfen Schema/Modus, FFmpeg-Vorschau-
  Funktionsaufruf mit simulierter Quelle sowie
  Streamlit-Beschriftung. Das waren die Tests vor Erhalt der echten Original-MP4; der vollständige Quelltest ist unten dokumentiert.
- **Echte Quellprüfung danach erfolgreich:** Die vom Betreiber bereitgestellte Original-MP4 wurde auf Laufzeit, Bildinhalte, harte Schnitte und zwei fehlerfrei abspielbare FFmpeg-Vorschauen geprüft. Der vollständige MP4-Reel-Export in der Streamlit-Browser-Sitzung bleibt separat offen.
- Eine manuell ausgewählte Szene darf nicht als Leistung
  der KI-Funktion vermarktet oder als unabhängige
  Szenenauswahl-Kundenzufriedenheit gewertet werden.
- Nach dem Widerrufstest ist `STAGING_PILOT_PASSWORD_1`
  deaktiviert. Zum späteren Pilot braucht es ein neues
  individuelles starkes Secret und die nötigen Datenschutzkontrollen.

## Erste Bedienungsprobe

Nach echter MP4-Prüfung: Video mit dem vorbereiteten JSON in
die geschützte Streamlit-App laden; zwei Vorschauen und
einen stummgeschalteten 9:16-Test-Reel-Export erstellen;
den freiwilligen Fragebogen nur als technische Rückmeldung
nutzen. Keine weitere OpenAI-Analyse starten.

**Keine unabhängigen Hotelbetreiber bisher getestet.**


## CI-Status – 25.12.2026

Der Implementierungscommit
[`f99189a6`](https://github.com/xElisao/ReelApp/commit/f99189a63ce939f7daa10045c9fd5117d6c75228)
wurde in
[GitHub Actions `51830248192`](https://github.com/xElisao/ReelApp/actions/runs/51830248192)
erfolgreich geprüft:

- **220 von 220 Tests bestanden** (gegenüber vorher 217).
- Demo-JSON: zwei gültige, nicht überlappende Zeitfenster;
  VeloCut-Vorschau-Engine akzeptiert den Bericht ohne OpenAI-API.
- Staging-Testoberfläche markiert manuell gewählte Demo-Szenen
  ausdrücklich als solche und lässt KI-Ergebnisse unberührt.
- Die Abhängigkeitschecks für **Python 3.12 und 3.13** sind grün.
- **Zum Zeitpunkt dieses CI-Laufs noch offen:** echte Quellprüfung; diese ist im folgenden Abschnitt dokumentiert. Ein unabhängiger Kundentest wurde weiterhin nicht durchgeführt.


## Echte Pexels-Quellprüfung – 25.12.2026

Der Betreiber hat die Originaldatei
`5498751-uhd_3840_2160_25fps.mp4` im Chat bereitgestellt.
Es wurde **kein Video** ins GitHub-Repository hochgeladen.

**Tatsächlich per FFprobe ermittelt:**
- MP4, 13.549.438 Bytes, Formatdauer **9,130 s**
  (Videostream 9,120 s).
- H.264 High Profile, `yuv420p`, **2560×1440 Pixel**
  (abweichend vom Dateinamen mit `3840_2160`),
  **25 fps**, **228 Video-Frames**.
- Enthält AAC-Audiospur.
- SHA-256 der geprüften MP4:
  `a7b1f97bae4860f00aca5c1472bf19b9f2eec3b37e7cd0a1f96abd81ff9c37cb`.

**Visuelle Einzelbildprüfung** bei 0,35 / 1,4 / 2,5 /
3,4 / 4,6 / 5,5 / 6,7 / 7,5 / 8,5 s:
- Durchgehender horizontaler Kameraschwenk vom Eingang über
  das Bett mit auffälligem Wandbild zum Fenster und schließlich TV.
- Es gibt **keine zwei voneinander unabhängigen Kameraszenen**.
  Die zwei Testzeitfenster zeigen denselben Raum aus
  unterschiedlichen Blickrichtungen.
- Mit der VeloCut-Heuristik `scale=320:-2,
  select='gt(scene,0.18)',showinfo` wurden
  **keine harten Szenenschnitte erkannt**.

**Echter FFmpeg-Vorschaudurchlauf** mit denselben Parametern
wie in `preview_clips._render_mp4` (`-ss`, `-t`,
`scale=720:720:force_original_aspect_ratio=decrease:force_divisible_by=2`,
24 fps, `libx264`, `crf=29`, `aac`):
- **0,30–3,10 s** → 720×406, 24 fps,
  2,833 s Containerdauer, 67.659 Bytes, AAC; vollständig dekodierbar.
- **4,80–7,60 s** → 720×406, 24 fps,
  2,833 s Containerdauer, 103.895 Bytes, AAC; vollständig dekodierbar.
- Unterschied zu 2,80 s Soll je Ausschnitt ist
  bedingt durch Frame-/Audio-Timestamp-Rundung.
- Die MP4 wurde manuell nicht als KI-Ergebnis bewertet.

**Qualitätssicherung aktualisiert:**
Die JSON-Datei dokumentiert die nachweislich geprüften Metadaten,
den SHA-256-Fingerabdruck und zutreffendere Szenentitel.
Der Demo-Import prüft den Upload-Hash **vor** der
FFmpeg-Verarbeitung. Das schützt vor versehentlich falschen
Pexels-Versionen oder Videodateien; für den Pilotversuch
muss genau diese MP4 verwendet werden. Andere echte
KI-Berichte bleiben davon unberührt.
`LAB_BUILD = "Hoteldemo 2 | 2026-12-25"`.

**Noch offen:** einmaliger Download/Upload-Test im echten
geschützten Streamlit-Browser mit der neu erstellten JSON,
9:16-Reel-Export inklusive Text/Design und Feedback-Download
mit exakt dieser Quelle. Danach begrenzte unabhängige
Nutzerprüfung; keine neuen API-Kosten für diese Demo.


## CI nach echter Video-Prüfung – 25.12.2026

Der Codecommit
[`6f7b315c`](https://github.com/xElisao/ReelApp/commit/6f7b315c056cdeec086752bdc53db43f021b4340)
wurde im GitHub-Actions-Lauf
[`51831174542`](https://github.com/xElisao/ReelApp/actions/runs/51831174542)
erfolgreich geprüft:

- **223 von 223 Tests erfolgreich**.
- Staging-Abhängigkeitschecks Python 3.12 und 3.13 erfolgreich.
- Neue Tests: reale Videometadaten im Demo-JSON, SHA-256-
  Quellenkontrolle für manuelle Demos, Ablehnung unpassender
  Originaldateien vor dem Preview-Rendern und unveränderte
  Kompatibilität gewöhnlicher KI-Berichte.
- Ein anfänglicher Fehlalarm im neuen statischen Test bezog sich
  auf den falschen (früheren) Vorschauaufruf des Entwicklerpfads.
  Der Test wurde auf den Demo-Import eingegrenzt;
  der anschließende vollständige CI-Lauf ist grün.
- **Kein OpenAI-API-Aufruf erforderlich**. Die große
  Pexels-MP4 bleibt ausschließlich außerhalb von GitHub.

**Noch offen:** Browser-Abnahme mit
`Hoteldemo 2 | 2026-12-25`, genau der hochgeladenen
Pexels-MP4 und der aktualisierten Demo-JSON. Die erste
individuelle Pilot-Passwortnummer ist nach dem
Widerrufstest weiterhin deaktiviert; für die interne
Browserprüfung kann der Entwicklerzugang genutzt werden,
ohne neue KI-Analyse auszulösen.


## Streamlit-Browserprüfung: zwei Hotel-Vorschauen (Betreiberbestätigung)

Der Betreiber hat die geprüfte Pexels-MP4 und das aktualisierte Demo-JSON
im Entwicklerzugang des geschützten VeloCut-Staging-Bereichs hochgeladen.
Auf die Anweisung, zu prüfen, ob zwei manuell vorbereitete Hotel-Szenen
sichtbar sind, antwortete er mit **„ja“**. Dies gilt als
**nutzerbestätigter Browser-Smoke-Test für den Demo-Vorschauimport**.
Keine unabhängige Browser-/Serverprüfung, Screenshots oder
Fehlerprotokolle liegen hierzu vor.

Die **manuelle** Herkunft der beiden Demo-Zeitfenster bleibt
gekennzeichnet. Ein 9:16-Reel-Export und der anschließende
Feedback-Download aus dieser konkreten Datei stehen noch aus.
Der Betreiber wurde ausdrücklich angewiesen, die kostenpflichtige
KI-Analyse nicht zu starten.


## Streamlit-Browserprüfung: Hotel-Reel-Export (Betreiberbestätigung)

Nach dem nutzerbestätigten Vorschauimport wurde der Betreiber gebeten,
beide Demo-Ausschnitte auszuwählen, 9:16 / 1080×1920,
Export direkt aus dem Original und stummen Ton einzustellen
sowie den Reel-Export im geschützten Entwicklerzugang zu starten.
Darauf meldete er **„fertig“**.

**Status:** Der Streamlit-Reel-Export ist **laut Betreiber abgeschlossen**.
Die tatsächliche Ausgabe-Datei wurde noch nicht an dieser Stelle
übermittelt oder unabhängig geprüft. Insbesondere werden
Auflösung, Dauer, ausgewählte Ausschnitte, Text-Sicherheitsabstände,
Tonspur und visuelle Exportqualität erst nach Einsicht in die
fertige MP4 verifiziert. Die zwei manuellen Demo-Ausschnitte bleiben
keine KI-Qualitätsbewertung.

**Nächster Schritt:** Fertige Reel-MP4 vom Betreiber in den Chat
hochladen lassen, Medienmetadaten und Bildinhalte kontrollieren,
dann nach erfolgreicher Abnahme den Feedback-Download
für die Hoteldemo prüfen. Kein neuer OpenAI-Aufruf nötig.


## Echte Reel-MP4-Abnahme (25.12.2026)

Der Betreiber hat nach dem erfolgreichen Export die fertige Datei
`velocut_test_reel_9x16_blur_mute_cut_social_1080p_original.mp4`
im Chat hochgeladen. Die Datei wurde daraufhin **unabhängig von der
Streamlit-Browsermeldung** mit FFprobe, FFmpeg-Dekodierung und
visueller Stichprobenprüfung an 8 Zeitpunkten untersucht.

### Medienparameter
- Container MP4, 613.947 Bytes (ca. 600 KiB).
- Ein H.264-Videostream, `yuv420p`, **1080×1920** (9:16).
- **24 fps**, **134 Bilder**, **5,5833 Sekunden**.
- **Keine Audiospur** vorhanden (gewünschter stummer Export).
- Vollständige FFmpeg-Dekodierung ohne Fehler.
- Überblendung/Blur-Ränder oben und unten, querformatiges
  Zimmerbild mittig. Keine schwarzen Leerränder erkennbar.

### Visuelle Prüfung

Einzelbilder bei 0,20 / 0,90 / 1,75 / 2,55 /
2,90 / 3,70 / 4,80 / 5,25 s inspiziert:
- Im ersten Ausschnitt Bett hinter Eingangsbereich;
  danach Blick auf Bett und Fenster mit dem auffälligen Wandbild.
- Die geplanten zwei **manuell gewählten Zeitabschnitte**
  sind in der Enddatei visuell erkennbar. Schnitt zwischen
  zwei Abschnitten derselben Kamerafahrt, kein
  Szenenwechsel zwischen verschiedenen Räumen.
- Bild stabil, Raum zu erkennen; der hohe Anteil unscharfer
  Flächen ist eine bewusste Folge des 9:16-Blur-Layouts.
- **Keine sichtbaren Titel, CTA oder Logos** in den
  geprüften Standbildern. Deshalb können Textabstände
  und Branding anhand dieses Exports nicht abgenommen
  werden. Der Export mit aktivierten Texteinblendungen
  wäre ein separater Test.
- Der User bestätigte 1080p, Originalquellen-Modus und
  stumm vor dem Export. Die Dateiprüfung bestätigt die
  Ausgabeparameter, beweist aber **nicht unabhängig**
  die interne Verarbeitungspipeline (Originalquelle
  statt Upscaling); dies bleibt eine Code-/UI-Aussage.
- Technisch geeigneter **Funktions-Smoke-Test**;
  **kein fertiges Hotel-Marketingbeispiel** und keinerlei
  unabhängiger Nachweis für die Qualität der
  automatischen KI-Szenenerkennung.

**Status:** Hotel-Demo-Import mit realer Pexels-MP4,
Vorschau, stummer 9:16-Reel-Export und Dateiprüfung
technisch bestanden. Keine OpenAI-Analyse erforderlich.
**Noch offen:** Freiwilligen Feedback-Download mit dieser
konkreten Hoteldemo im Browser prüfen und erst danach
begrenzten, datenschutzbewussten Test mit unabhängigen
Nutzern planen. Vor einem öffentlichen Werbebeispiel
sollten zumindest Bildvielfalt und Text/CTA verbessert
werden. Kein Originalvideo und kein fertiger Reel-Export
im GitHub-Repository gespeichert.


## Zweite reale MP4-Abnahme: Modern-Texte (25.12.2026)

Der Betreiber hat nach Aktivieren der optionalen Texteinblendungen
und der Designvorlage **„Modern (linksbündig)“** eine zweite
fertige MP4 direkt im Chat bereitgestellt:
`velocut_test_reel_9x16_blur_mute_cut_text_modern_social_1080p_original.mp4`.

**Datei technisch unabhängig geprüft:**
- MP4 / H.264, `yuv420p`, **1080×1920** (9:16).
- **134 Frames**, **24 fps**, **5,5833 s**, **625.312 Bytes**.
- **Keine Audiospur**; gewünschte Stummschaltung erfolgreich.
- Vollständige Dekodierung mit FFmpeg: ohne Fehlermeldung.
- SHA-256: `1c9779a6e1d2a6095de78c6fe4948a76eb4e2a46daab2648fc8e5233276039d7`.
- Diese User-MP4 bleibt **außerhalb** des GitHub-Repositories.

**Visuelle Einzelbildprüfung** bei 0,25 / 0,75 / 1,35 /
1,95 / 2,50 / 2,85 / 3,55 / 4,35 / 5,15 s
sowie Einzelbildansicht in Originalgröße:
- Einstiegstitel **„Ein Ort zum Abschalten“** ist gut lesbar
  auf dunklem Hintergrund, zweizeilig und linksbündig im
  oberen Bereich des sichtbaren Zimmerbildes platziert.
  Er ist vollständig im Bild, nicht am Rand abgeschnitten.
- Schlusszeile **„Jetzt entdecken“** erscheint gegen Ende,
  ebenfalls weiß auf dunkler Fläche, linksbündig und
  gut lesbar. Keine abgeschnittenen Zeichen.
- Blur-Hintergrund oben und unten, querformatiges Zimmerbild
  mittig. Keine erkennbaren schwarzen Leerränder.
- Der Titel liegt teilweise über dem auffälligen Wandbild;
  die Schlusszeile über dem Bett. Das überdeckt etwas
  Motivfläche, ist aber für die technische Demo kein
  Fehler. Eine alternative Positionierung wäre eine
  mögliche spätere Designoptimierung.
- **Social-App-Overlays nicht live überprüft:** Die Texte
  haben augenscheinlich gute Ränderabstände, aber eine
  plattformspezifische Darstellung auf Instagram/TikTok
  ist ohne echten Upload/Screenshot nicht bestätigt.
- **Originalquellen-Modus** ist gemäß Bedienanweisung
  aktiviert worden, wird von den Medienmetadaten allein
  jedoch nicht unabhängig belegt.
- Es ist eine **manuell definierte** Zwei-Ausschnitt-Demo
  derselben 9,13-Sekunden-Zimmerkamerafahrt. Kein
  Beleg für KI-Szenerkennung oder Kundeninteresse.

**Fazit:** Zweiter 1080p-Reel-Export mit modernem Titel und
Schlusszeile ist **technisch bestanden und visuell für
eine interne Demo geeignet**. Keine zusätzlichen
OpenAI-API-Kosten erforderlich.

**Nächste Schritte:** freiwilligen Marktpilot-Feedbackdownload
für exakt diese Demo im Browser testen; danach
Einladung von einzelnen unabhängigen Nutzern erst nach
Prüfung von Hosting/Datenverarbeitung und mit neuem
individuellem Passwort (der frühere Pilot-Secret-Slot
ist durch den Widerrufstest deaktiviert). Einen echten
Hotel-Nutzertest mit eigenem 20–60-Sekunden-Material
kann dieses kurze Pexels-Muster nicht ersetzen.


## Hotel-Demo-Feedback-JSON-Abnahme (25.12.2026)

Nach dem visuell und technisch geprüften Reel mit Modern-Texten
hat der Betreiber im geschützten Streamlit-Entwicklerzugang den
freiwilligen Markttest-Fragebogen ausgefüllt, eine Feedback-JSON
heruntergeladen und im Chat übermittelt.

**Technisches Prüfergebnis: 13/13 Schema-Prüfungen bestanden.**
Geprüft wurden: JSON-Objekttyp, exakt erlaubte äußere Schlüssel,
Versionsnummer, Produktbezeichnung, gültige Pilotgruppe,
erlaubter Abschlussstatus, drei exakt erwartete Rating-Schlüssel,
Ganzzahligkeit der Ratings, Ratings im Bereich 1–5, erlaubte
Antwort auf Testkauf-Frage, gültiges Preisband, Länge/Typ des
optionalen Freitexts sowie der feste Interpretationshinweis.
Die empfangene JSON-Datei war **492 Bytes** groß.
Keine Rohantworten oder Videos wurden ins GitHub-Repository
übernommen. Es fand keine zusätzliche KI-Analyse statt.

**Gesamtstand Hoteldemo:** upload einer tatsächlich geprüften
9,13-Sekunden-Pexels-MP4 → manuell definiertes,
passend geprüftes Demo-JSON → zwei Vorschauen → stummer
1080×1920-Reel-Export ohne Text → zweiter, unabhängig visuell
kontrollierter Reel-Export mit Modern-Titel und CTA →
freiwilliger Feedback-JSON-Download **technisch bestanden**.

**Einschränkungen für die Marktvalidierung:**
- Nur interner Betreiber-Funktionstest, **kein unabhängiger Kunde**.
- Die Szenen wurden **manuell** ausgewählt; Ratings zur
  Szenenauswahl sind **keine KI-Leistungsbewertung**.
- Rückmeldungen zu Kaufabsicht und Preisspanne sind reine
  Testeingaben, keine Bezahlung oder bestätigte Nachfrage.
- Auch der getrennte Pilotmodus erlaubt derzeit nur
  Video + **bereits gespeichertes JSON**, nicht die eigentliche
  KI-Analyse. Bei realen Testern müssen Bedienungsbeurteilung
  und KI-Qualität strikt getrennt erhoben werden.
- Ein neunsekündiger Stock-Clip mit einer Kamerafahrt ist
  **keine repräsentative reale Unterkunftsaufnahme**.
- Der vorherige Pilotpasswort-Slot 1 bleibt deaktiviert.
  Datenschutz-/Hostingprüfung und neues individuelles
  Pilotpasswort sind vor externer Einladung notwendig.

**Nächster inhaltlicher Meilenstein:** Erstes freiwilliges,
unabhängiges Bedienungsfeedback mit klarer Kennzeichnung
„Demo ohne KI-Analyse“; später reale Hotel-Aufnahmen
und die echte automatische Szenenauswahl getrennt testen.
