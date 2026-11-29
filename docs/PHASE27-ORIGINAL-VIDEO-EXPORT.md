# Phase 27 – Hochwertiger Export aus Originalvideos (Labor)

**Stand:** 29.11.2026 · ausschließlich geschützter Branch
`feature/velocut-2-video-analysis`. Produktiver Branch `main`, Stripe, Kundendaten
und KI-Analyse-Pipeline werden **nicht** verändert.

## Motivation

Der vorherige A/B-Test (`docs/PHASE26-OUTPUT-RESOLUTION.md`)
bestätigte: 1080 × 1920 aus auf höchstens 720px reduzierten
Vorschauclips erhöht zwar die Ausgabegröße, nicht die Kameradetails.
Für echte Qualität müssen dieselben, bereits geprüften Schnittzeiten
direkt auf die Originalaufnahmen angewendet werden.

## Neue Funktion

- Nach vorhandenem JSON-/Video-Vorschau-Workflow steht beim Reel-Export
  die Auswahl **„Quelle für den fertigen Export“** bereit:
  - **Vorschauclips** (Standard; identischer bisheriger Ablauf)
  - **Originalvideos (mehr Bilddetails, Test)** (ausdrücklich zu wählen)
- Originalvideo-Dateien werden **nicht** in der Session gespeichert:
  Streamlit vergleicht erneut die SHA-256-Hashes der Uploads mit den
  beim Szenen-Preview gespeicherten Hashes, einschließlich Reihenfolge.
  Bei fehlenden/anderen Dateien wird die neue Option gesperrt; ein
  alter MP4-Download wird durch die geänderte Cache-Signatur ungültig.
- Für den Originalexport werden ausgewählte `source_id`-Werte
  **nur anhand der festen Upload-Reihenfolge** (`video-1` usw.)
  auf lokale temporäre Originalpfade gemappt. Vor FFmpeg prüfen
  `ffprobe`, Videolänge (maximal 60,05 s), Quelldatei und alle
  Endzeiten die Zuordnung; keine willkürlichen Quellpfade im UI.
- FFmpeg liest pro ausgewähltem Segment direkt aus dem Original:
  `-ss <start> -t <dauer> -i <lokaler Dateipfad>`.
  Re-Encoding erzeugt 9:16 in 540×960 oder 1080×1920 (24 fps).
  Hintergründe, Audio, direkter Schnitt / Überblendung,
  Modern/Klassisch, Markenfarbe, Logo und Social-Schutzzonen
  benutzen denselben bewährten Rendergraphen.
- Für veränderte Schnittzeiten wird die vorhandene lokale
  Bildwechsel-Prüfung erneut ausgeführt, ohne zuerst
  720px-Zwischenclips zu erstellen.
- Originalexport-Timeout bis 300 Sekunden; höhere Serverbelastung,
  keine Zusage gleichbleibender Geschwindigkeit.
- Datei-Suffix bei der neuen Option: `_original.mp4`.
  Neue Testkennung: `Originalexport 1 | 2026-11-29`.
- **Kein neuer OpenAI-Aufruf:** Video und gespeichertes
  Analyseergebnis werden nur lokal per FFmpeg verarbeitet.

## Grenzen und Sicherheitsaspekte

- Die ursprünglichen Zeitfenster können weiterhin ungenaue Schnitte
  oder unerkannte Bewegungen enthalten; „direkt aus Original“
  bedeutet nicht automatisch KI-genaueres Timing.
- Ein 1080p-Export verbessert Bilddetails nur, wenn die
  Originaldatei die entsprechenden Details tatsächlich besitzt.
- Hohe Auflösungen und untypische Quellseitenverhältnisse
  benötigen weitere Praxisprüfung (inklusive Titelpositionen).
- Nicht automatisch aus niedriger Vorschau auf Originale umstellen:
  Nur bewusst aktivierte, hashbestätigte Originaldateien.
- Keine Speicherung/Versionierung von Nutzervideos in GitHub.

## Abnahmeplan

- Unit-Tests: erlaubte Quellen, ungültige Zuordnungen/Zeiten,
  Fallback-Kompatibilität, geänderte Szenen/Shot-Grenzen,
  Cache-Ungültigkeit und Exportlabels.
- Echte FFmpeg-Tests: synthetisches hochauflösendes Original,
  zwei zeitversetzte Szenen, 1080×1920, 24 fps,
  Audio/Mute, Übergänge, Titel und Social-Schutz.
- GitHub Actions: komplette Suite inklusive Staging-
  Abhängigkeiten Python 3.12/3.13.
- Manueller Praxistest: Reboot, `Originalexport 1` sichtbar,
  vorhandenes Video und JSON ohne neue KI hochladen,
  Quelle **Originalvideos** + Auflösung **1080 × 1920**,
  MP4 erstellen und auf Bilddetails sowie Laufzeit prüfen.
