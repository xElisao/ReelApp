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


## Echter Nutzer-Praxistest des Originalexports (18.12.2026)

**Ergebnis: Technischer und visueller Originalvideo-Exporttest bestanden.**
Der Nutzer hat nach Umstellung auf `Originalvideos (mehr Bilddetails, Test)`
und `Hochauflösend (1080 × 1920, Test)` die Datei
`velocut_test_reel_9x16_blur_mute_cut_text_brand_modern_social_1080p_original.mp4`
im Chat bereitgestellt. Die tatsächliche MP4 wurde lokal mit FFprobe,
FFmpeg und Einzelbildern geprüft. Die Datei bzw. Kameradaten wurden
**nicht** ins GitHub-Repository hochgeladen.

| Prüfung | Bisheriges Full-HD aus Vorschau | Neues Full-HD aus Original |
|---|---:|---:|
| Codec | H.264 | H.264 |
| Auflösung | 1080 × 1920 | 1080 × 1920 |
| Framerate | 24 fps | 24 fps |
| Dauer / Videoframes | 6,000000 s / 144 | 6,000000 s / 144 |
| Pixel format | yuv420p | yuv420p |
| Audiospur | Keine | Keine |
| Dateigröße | 1.373.885 Byte | 1.633.253 Byte |
| Vollständige Dekodierung (`ffmpeg -v error -xerror`) | Fehlerfrei | Fehlerfrei |

Die Datei aus dem Original ist ca. **18,88 % größer**. Die beiden
Szenen (Bergstraße und Bergtal) sind in den geprüften Frames
bei **0,5 / 1,3 / 2,4 / 3,5 / 4,7 / 5,5 Sekunden** vorhanden.

**Sichtbare Bilddetails:** Das Original-Render zeigt an entsprechenden
Bildstellen feinere Strukturen in Bergen, Straße und Vegetation.
Als objektive *Indikator*-Stichprobe wurde im scharfen Bild
(Koordinaten `x=230..850, y=820..1030`) die Laplacian-Varianz
berechnet. Bei `t=0,5s`: Vorschau **112,9**, Original **243,2**
(ca. **2,15×**). Bei `t=3,5s`: Vorschau **141,8**, Original
**340,2** (ca. **2,40×**). Diese Kantenenergie ist kein alleiniger
Beweis subjektiver Qualität oder Quellauflösung; der visuelle
Vergleich unterstützt aber einen echten Detailgewinn gegenüber
dem hochskalierten Vorschau-Export.

**Text-/Social-Layout:** Neuer Anfangstitel **„Sehr cool“**
und Schlusszeile **„noch besser“** sind in Weiß auf
dunkelblauer Fläche sichtbar. Die Social-Textflächen liegen
links im scharfen Mittelbild und sind nicht abgeschnitten.
Detektierte blaue Flächen bei 0,5 s: ca.
`x=124..437, y=690..770`; bei 5,5 s:
`x=124..519, y=1128..1209`. Der scharfe Mittelbildbereich
bei diesem 16:9-Quellmaterial liegt ungefähr von `y=656..1264`.
Kein überprüfbarer App-Player-Safe-Area-Nachweis für alle Geräte.

**Wichtig: Kein streng identischer Text-/Dateigrößen-A/B-Test:**
Das ältere Full-HD hatte den Titel **„Tolles Bild“** und die
Schlusszeile **„Coole Bilder“**. Der neue Originalvideo-Export
enthält andere Texte. Auch die Dateigrößenzunahme darf daher nicht
nur der Quellschärfe zugeschrieben werden. Die Szenenmotive und
die Exporteinstellungen (1080 × 1920, blur, mute, cut, brand,
modern, social) sind vergleichbar.

**Noch offen:** Laufzeit und Serverressourcen beim Rendern wurden
nicht gemessen; tatsächlicher TikTok-/Instagram-Player-Check und
Praxistests mit stark abweichenden Seitenverhältnissen fehlen.
Dass eine MP4 mit `_original` über die Staging-App erzeugt wurde,
belegt den funktionierenden Nutzerworkflow in diesem Fall; der
vollständige Produktionspfad und App-Sicherheit benötigen weiterhin
separate Tests. Keine neue OpenAI-Analyse für den Export nötig.
