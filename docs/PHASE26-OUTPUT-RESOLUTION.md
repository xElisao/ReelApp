# Phase 26 – Optionale Exportauflösung 1080 × 1920 (Labor)

**Stand:** 29.11.2026. Nur Branch `feature/velocut-2-video-analysis`; keine Änderung an
`main`, Stripe, Kundendaten oder Zugriffsschutz der Test-App.

## Ausgangslage und Entscheidung

Der bestehende Reel-Export rendert auf **540 × 960 Pixel / 24 fps**.
Die lokalen Szenenvorschauen werden vorher in `preview_clips.py`
mit `scale=720:720:force_original_aspect_ratio=decrease`
auf maximal **720 Pixel Kantenlänge** reduziert. Ein Full-HD-Export
aus diesen MP4-Vorschauen ist daher zunächst ein **Upscale**, keine
Wiederherstellung verlorener Originaldetails. Wir kennzeichnen die
Funktion ausdrücklich als *Test-Hochformat*, nicht als bereits
vollwertige Produktionsqualität. Für wirkliche Details muss später
beim Endexport das Originalvideo erneut mit den gespeicherten
Schnittzeitfenstern verarbeitet werden (ohne neue KI-Analyse).

## Änderung

- Neue Wahl im geschützten Streamlit-Labor:
  **Standard (540 × 960, schneller)** oder
  **Hochauflösend (1080 × 1920, Test)**; Standard bleibt voreingestellt.
- `render_test_reel(..., output_resolution="standard"|"full_hd")`
  akzeptiert ausschließlich feste Werte, vor FFmpeg validiert.
- FFmpeg skaliert Leinwand, scharfes Mittelbild und Blur-/Letterbox-
  Hintergrund passend auf 1080 × 1920. 24 fps, H.264, YUV420p und
  Audiowahl bleiben erhalten; bei Full-HD wird CRF **24** statt **28**
  verwendet (bessere Qualität, höherer Aufwand und größere Dateien).
- Titel, CTA, Schrift, Zeilenumbruch, Textflächen, Logo-Abstände und
  Social-Schutzkorridor werden mit Faktor 2 skaliert. Ein vorbereitetes
  Logo wird für das größere Bild mit Lanczos skaliert; dies erzeugt
  **keine neuen Bilddetails**. Standard-Graphen behalten ihre Positionen.
- Für den Full-HD-Test: maximales Ausgabevolumen 80 MB statt 40 MB,
  separates Renderlimit 200 s in Staging statt 100 s. Die teurere
  Option wird **nicht automatisch** verwendet.
- Die Qualitätswahl wird in die Reel-Cache-Signatur aufgenommen:
  Beim Umschalten darf kein altes Video als aktueller Export erscheinen.
  Downloads enthalten bei Test-Hochformat das Suffix `_1080p`.
- Neue Testversionskennung: `Exportqualität 1 | 2026-11-29`.

## Tests und offene Punkte

- Ungültige Qualitätswerte und mögliche Filter-Manipulationen werden
  vor dem lokalen FFmpeg-Aufruf abgewiesen.
- Graphvergleich prüft unveränderten 540p-Standard und korrekte
  Verdopplung von Leinwand, Text-/Social-Positionen und Logo.
- Echter Full-HD-MP4-Test mit synthetischen Clips, Firmenfarbe,
  modernem Titel, Schlusszeile und Logo. `ffprobe` prüft 1080 × 1920,
  24 fps, 48 Frames bei 2 s sowie Videospur; FFmpeg prüft Farbpixel.
- UI-Regressionsprüfung sichert Auswahl, Cache-Signatur, Dateinamen.
- Erst nach grünem GitHub-CI und manuellem Export darf der Teiltest
  abgenommen werden; reale Smartphones und unterschiedliche Ausgangs-
  videos bleiben zusätzlich zu testen.
- **Nicht erfüllt:** Export direkt aus dem hochauflösenden Original;
  dokumentierter Folgeschritt, damit „1080p“ nicht fälschlich als
  höhere *Quellbildschärfe* verkauft wird. Keine zusätzlichen
  OpenAI-Aufrufe oder KI-API-Kosten für diese Änderung.

## Verifizierter GitHub-CI-Stand (29.11.2026)

Commit [`0b35f9b`](https://github.com/xElisao/ReelApp/commit/0b35f9b26dac32309e278eae0fae169787bfabed)
wurde in GitHub Actions mit Lauf
[`46276438049`](https://github.com/xElisao/ReelApp/actions/runs/46276438049)
geprüft:

- **197 von 197 automatisierten Tests bestanden**; enthalten ist der
  echte Full-HD-MP4-Exporttest mit Text, Markenfarbe und Logo
  (`test_real_hd_mp4_with_social_text_logo_and_brand_color`).
- Staging-Abhängigkeiten unter **Python 3.12 und 3.13 erfolgreich**.
- Die Quellbildgrenze von max. 720px bei Vorschauclips bleibt bestehen:
  **ein 1080p-Container ist kein Beweis höherer Motivdetails**.
- **Manuelle Abnahme offen**: Nach Reboot das Versionslabel
  `Exportqualität 1 | 2026-11-29` und einen echten Export mit beiden
  Qualitätsstufen prüfen; Dateigrößen, Layout und Verarbeitungszeit
  vergleichen. Nur die geschützte Staging-Test-App verwenden.


## Echter Nutzer-MP4-Test: 1080 × 1920 (29.11.2026)

**Getestete Datei:** Vom Nutzer nach Aktivierung von
`Hochauflösend (1080 × 1920, Test)` bereitgestelltes MP4 mit
`blur / mute / cut / text / brand / modern / social / _1080p`.
Der Clip wurde nicht ins öffentliche Repository geladen.

**Unabhängig per `ffprobe` ermittelt:**
- Auflösung: **1080 × 1920 Pixel**, H.264 / yuv420p
- Laufzeit: **6,000000 s**, Bildrate **24 fps**, **144 Frames**
- Ton: **keine Audiospur** (wie vom Nutzer gewählt)
- Größe: **1.373.885 Bytes** (ca. 1,37 MB dezimal)
- Dekodierung aller Frames mit `ffmpeg -v error -xerror -f null`:
  **fehlerfrei**

**Bild- und Social-Layout-Prüfung:**
- Stichproben bei 0,5 / 2,5 / 3,5 / 5,5 Sekunden aus der MP4 erzeugt
- Anfangstitel **„Tolles Bild“**, Schlusszeile **„Coole Bilder“**
  sichtbar und lesbar, dunkle Markenfarbfläche und weiße Schrift
- Bei 0,5 s: gemessene passende blaue Pixel im Titelbereich
  ungefähr **x=124–460, y=690–769**; bei 5,5 s im CTA-Bereich
  ungefähr **x=124–517, y=1130–1209**.
- Beim getesteten 16:9-Material liegt das scharfe Mittelbild
  ungefähr **y=656–1264**, somit sind die beiden Textflächen
  vollständig darin und die rechte App-Aktionsspalte bleibt frei.
  Dies ist **keine plattformübergreifende Safe-Area-Garantie**.
- Vergleich mit dem zuvor bereitgestellten 540 × 960-MP4
  (ebenfalls 6,0 s und 144 Frames): **284.186 Bytes** gegenüber
  **1.373.885 Bytes** (Faktor ca. 4,83). **Achtung:** Die
  Texteinblendungen unterscheiden sich zwischen diesen zwei
  Dateien, deshalb ist dieser Größenvergleich **kein streng
  kontrollierter A/B-Qualitätsvergleich**.
- Ein Logo war im Nutzer-MP4 **nicht** enthalten; diese Kombination
  wurde nur in automatisierten FFmpeg-Tests bestätigt.
- Die **Renderdauer** wurde nicht gemessen; kein Beleg, dass
  Full-HD auf dem Streamlit-Server ausreichend schnell ist.

**Ergebnis:** Der **manuelle technische Full-HD-MP4-Test ist
bestanden** (Format, Laufzeit, Darstellung, Dekodierung und
Textposition). **Noch offen**: kontrollierter Standard-vs.-Full-HD-
Vergleich mit identischem Text und Videomaterial, Geschwindigkeits-
messung, Test im tatsächlichen Instagram-/TikTok-Player sowie
hochqualitativer Originalvideo-Export. Die 1080-Pixel-Breite
bleibt bei den aktuellen Preview-Quellen **Upscaling**, keine
wiederhergestellte Kameraschärfe. **Keine neue OpenAI-Analyse
erforderlich.**


## Kontrollierter A/B-Praxistest Standard vs. Full-HD (29.11.2026)

Nach dem ersten 1080p-Test hat der Nutzer **dieselben beiden Szenen
mit denselben Texten** (Titel `Tolles Bild`, Schlusszeile
`Coole Bilder`), der gleichen Firmenfarbe `#245582`, Modern-Layout,
aktiviertem Social-Schutz, unscharfem Hintergrund, direktem Schnitt
und ohne Ton nochmals mit **Standard (540 × 960)** exportiert.

**Geprüfte Originaldateien aus dem Chat** (nicht ins öffentliche
Repository hochgeladen):
- Standard: `velocut_test_reel_9x16_blur_mute_cut_text_brand_modern_social (2).mp4`
- Full-HD: `velocut_test_reel_9x16_blur_mute_cut_text_brand_modern_social_1080p.mp4`

| `ffprobe` / Decoderprüfung | Standard | Full-HD |
|---|---:|---:|
| Auflösung | 540 × 960 | 1080 × 1920 |
| Dauer | 6,000000 s | 6,000000 s |
| Videobilder / Bildrate | 144 / 24 fps | 144 / 24 fps |
| Codec / Pixelformat | H.264 / yuv420p | H.264 / yuv420p |
| Audiospur | Keine | Keine |
| Dateigröße | **284.101 Bytes** | **1.373.885 Bytes** |
| Volldekodierung (`ffmpeg -v error -xerror`) | Fehlerfrei | Fehlerfrei |

Full-HD enthält **viermal so viele Bildpunkte pro Frame**, benötigt
hier aber **4,836-mal so viel Speicher**. Die Dateigrößenzunahme
entspricht keiner proportionalen Zunahme echter Motivdetails.

**Kontrollierter Bildvergleich:** Bei 0,5 s und 5,5 s sind Titel
und Schlusszeile in beiden Versionen klar erkennbar, mit
dunkelblauer Fläche und weißer Schrift im scharfen 16:9-Mittelbild.
Die Bildinhalte stimmen an diesen Zeitpunkten überein. Nach
Downscaling der Full-HD-Datei auf 540 × 960 mit Lanczos erreicht
das vollständige 144-Frame-Video gegenüber Standard einen
mittleren SSIM-Wert von **0,97289** (Minimum 0,96558);
dies misst die *Ähnlichkeit der beiden Exporte* bei gleicher
Bildgröße, **nicht** die Qualität gegenüber den Kameraoriginalen.

**Praxiseinschätzung:** Die optionalen 1080p-Reels sind als
hochaufgelöste Container inklusive proportional skalierter
Texteinblendungen technisch funktionsfähig. Weil der Endexport
noch aus höchstens 720 px großen Preview-Clips statt aus
Originalaufnahmen arbeitet, ist eine substanzielle Verbesserung
der Motivschärfe dadurch nicht belegt. Für die spätere Produktqualität
hat **direktes Rendern aus den Originalvideos unter Wiederverwendung
der gespeicherten Schnittzeiten** Vorrang vor weiterem Upscaling.

**Offen:** Rendering-Zeiten beider Qualitätsstufen am
Staging-Server messen, Export direkt aus Originalvideodateien
implementieren und technisch absichern, anschließend finale
App-Ansichten bei Instagram/TikTok prüfen. Keiner dieser
Punkte wird durch diesen A/B-Test bereits erledigt.
