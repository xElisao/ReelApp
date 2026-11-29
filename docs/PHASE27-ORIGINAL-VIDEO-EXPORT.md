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

## CI-Status – verifiziert am 29.11.2026

Der implementierende Commit
[`6446fa1f`](https://github.com/xElisao/ReelApp/commit/6446fa1fcaa5717a281254e9c62f16407f7084c6)
wurde in GitHub Actions mit Lauf
[`46278304409`](https://github.com/xElisao/ReelApp/actions/runs/46278304409)
erfolgreich geprüft:

- **204 von 204 Tests bestanden** (gegenüber vorher 197).
- Echte FFmpeg-Originalvideo-Tests: synthetische 1280×720-Quelle,
  zwei unterschiedliche Schnittzeitfenster, 1080×1920-Ausgabe,
  H.264, 24 fps, 48 Bilder und fehlerfreie Volldekodierung.
- Echte Audio-/Fade-Prüfung mit Originalton, Ausgabedauer 1,5 s.
- Strenge Ablehnung falscher Quell-ID, fehlender Dateien
  und überlanger Schnittzeitfenster.
- Regression für manuell veränderte Szenen: Shot-Grenzen werden
  kontrolliert; keine unnötigen 720px-Zwischenclips.
- Streamlit-Absicherung: Hash-Bedingung, deaktivierter Render-Button
  bei Quellmismatch, Cache-Unterscheidung und Dateinamenssuffix.
- **Staging-Abhängigkeiten Python 3.12 und Python 3.13 erfolgreich**.

**Einschränkung:** Das ist eine erfolgreiche automatisierte Abnahme.
Die konkrete Streamlit-Browser-Sitzung und das reale Nutzer-Originalvideo
sind noch nicht mit dieser Änderung getestet. Keine Freigabe
für den öffentlichen Verkauf oder eine Garantie für perfekte Schnitte.
