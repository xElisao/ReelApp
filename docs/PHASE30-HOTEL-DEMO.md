# Phase 30 – Hotel-Demo mit manuell vorbereiteten Zeitfenstern

**Stand:** 25.12.2026 · ausschließlich geschützter Entwicklungsbranch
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

Diese generischen Namen behaupten keine individuellen Bildinhalte.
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
  Streamlit-Beschriftung. Die tatsächliche Pexels-MP4
  konnte noch nicht dekodiert oder auf harte Schnitte geprüft werden.
- **Echte Quellprüfung offen:** Der Betreiber lädt die Pexels-MP4
  von der Website herunter und stellt sie für eine kontrollierte
  technische Prüfung bereit. Vor dem externen Pilottest
  müssen Laufzeit, tatsächliche Motive, Vorschauen und Export
  mit genau dieser Datei abgenommen werden.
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
- **Unverändert offen:** Prüfung der tatsächlich von Pexels
  heruntergeladenen MP4 auf Laufzeit, harte Schnitte,
  Vorschau- und Reel-Qualität. Bis dahin kein unabhängiger
  Kundentest mit diesem konkreten Material.
