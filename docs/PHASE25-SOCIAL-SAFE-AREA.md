# Phase 25 – Instagram/TikTok-Schutzbereich für Text und Logo

**Datum:** 24.11.2026; ausschließlich geschützte Branch
`feature/velocut-2-video-analysis` / Streamlit-Test-App.
**Produktives `main`, Checkout und Kundendaten unverändert.**

## Ziel

In Instagram Reels und TikTok liegen App-Bedienelemente
oben, unten und rechts über dem eigentlichen 9:16-Video.
Titel, Handlungsaufforderung (CTA) und Markenlogo
sollen deshalb optional in einem vorsichtig gewählten
zentralen Bereich angeordnet werden.

Die konkrete App-Oberfläche hängt von Gerät, Plattform,
Beschriftungslänge und Anzeigenformat ab. **Kein Versprechen,
dass ein und dieselbe Position in jeder Ansicht garantiert
frei bleibt.** Die fertige MP4 vor Veröffentlichung auf dem
Zielgerät / in der Plattformvorschau prüfen.

## Quellen und konservativer Bereich

**Meta / Instagram Reels (Ads Guide, Stand Nov. 2026):**
ungefähr **14 % oben**, **35 % unten** und **6 % an
beiden Seiten** frei von wichtigen Texten und Logos lassen.

**TikTok (Auction In-Feed Ads, Juni 2026):** Safe-Zone-
Dateien sind abhängig von Hochkant-/Querformat,
Zeilenzahl der Anzeige und Zusatzformaten. Bei 9:16
Kopfzeile, unterer Beschriftungsbereich und rechte
Aktionsleiste beachten. Die offizielle Hilfe erklärt,
dass die Live-Ansicht je nach Gerät anders aussehen kann.

Für unsere Laborgröße **540 × 960** wird bewusst
ein konservativer **gemeinsamer Korridor** verwendet:

| Kante | Koordinate in Export |
|---|---:|
| Links | x = 60 |
| Rechts | x = 390 (rechts 150 px freihalten) |
| Oben | y = 145 |
| Unten | y = 615 (unten 345 px freihalten) |

Die zusätzliche rechte Freifläche ist absichtlich
**größer** als Metas Seitenempfehlung, da dort
Interaktionssymbole und Werbung erscheinen können.
Für andere TikTok-Captionlängen und Platzierungen
ist das eine **Vorsichtsmaßnahme**, keine garantierte
Norm-/Plattformzertifizierung.

Offizielle Hinweise:
- Meta Instagram Reels Ad Specifications:
  https://en-gb.facebook.com/business/ads-guide/update/video/instagram-reels
- TikTok Auction In-Feed Ads, Safe Zone und
  Download-Dateien:
  https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?lang=en-GB

## Benutzeroberfläche

Neuer Schalter bei der Erstellung des Test-Reels:

**`📱 Instagram & TikTok (optional)` →
`Texte und Logo vor App-Schaltflächen schützen`**

- Voreinstellung **ein** (künftige neue Reels damit
  vorsichtiger angeordnet).
- Wer die bisherigen exakten Layoutpositionen möchte,
  kann den Haken **ausschalten**.
- Auch bei **Logo ohne Text** wird das Logo in den
  sicheren Bereich geschoben.
- Der Schalter ist in der **Reel-Cache-Signatur**.
  Beim Ein-/Ausschalten darf keine alte Video-Vorschau
  als aktuelle MP4 erscheinen.
- Neue Downloadnamen bei aktivem Schutzmodus enthalten
  `_social`; weder neue OpenAI-Anfragen noch
  zusätzliche KI-Kosten.
- Versionskennung:
  **`Social-Schutzbereich 1 | 2026-11-24`**.

## FFmpeg-Rendering und Sicherheit

In `reel_export.py`:
- `safe_area_mode` strikt auf `"off"` und
  `"social"` eingeschränkt, Standard `"off"`
  für bestehende Python-Aufrufer (**Abwärtskompatibilität**).
- Bei ausgeschaltetem Schutz bleiben Klassisch/
  Modern und die alte Logo-Position unverändert.
- Bei aktivem Schutz:
  - PNG-Logo innerhalb des Bereichs auf **x=72, y=152**
    (auf maximal 144×88 Pixel normalisiert).
  - Titel unterhalb des Logos:
    Klassisch **y=272**, Modern **y=285**;
    textbezogene Pixelbreiten werden mit derselben
    installierten DejaVu-Schrift via Pillow gemessen,
    dann in Zeilen von höchstens **280 Pixel** umgebrochen.
  - CTA am mittleren unteren Rand:
    Klassisch **y=600−text_h**, Modern **y=595−text_h**,
    ohne UI-kritischen unteren Rand.
  - Schriftgrößen 27 bzw. 26 Pixel, Rahmenbreite 10,
    Zeilenabstand 5. Klassisch im zentralen Korridor
    zentriert, Modern linksbündig bei x=72.
  - Bei mehr als 7 Zeilen wird mit verständlicher
    Meldung abgebrochen, statt unsichtbaren Text zu
    erzeugen. Sämtliche Benutzertexte bleiben wie
    zuvor validiert in temporären UTF-8-Textdateien;
    keine Nutzereingabe direkt in FFmpeg-Filtercode.
- Titel/CTA werden nur innerhalb ihrer bisherigen
  jeweils etwa 2 Sekunden angezeigt. Das Logo bleibt
  während des gesamten Reels sichtbar.
- Farbe, Audio, Übergänge, MP4-Laufzeit sowie
  übrige Videoverarbeitung bleiben unverändert.

## Test und Abnahme

Neue Datei `tests/test_reel_social_safe_area.py`:

1. Nur `"off"` / `"social"` werden vor FFmpeg
   zugelassen, keine Filter-Injection über den Parameter.
2. Ohne Schutz entspricht der Graph genau dem
   vorherigen Verhalten.
3. Textumbruch mit echter Font-Pixelmessung,
   beide Vorlagen und alle festen Schutzpositionen.
4. **Echte synthetische MP4-Exports** mit
   Farbe + Titel + CTA + Logo + 0,5-s-Fade,
   mit/ohne Audio, Klassisch und Modern.
   Exakte Videolänge/Bildanzahl, Positionierung und
   reservierte Bereiche werden kontrolliert.

**CI erfolgreich:** **188 von 188 Tests** (184 bestehende +
vier neue Social-Schutzbereich-Tests). GitHub-Actions-
Push-/PR-Läufe auf Commit `d55d410d` erfolgreich,
insbesondere `unit-tests` mit echten FFmpeg-Exports
für Klassisch/Modern, Markenfarbe und Logo.
Staging-Abhängigkeiten Python 3.12/3.13 ebenfalls grün.
Der nachfolgende Testpositions-Fix `9ab31ec5`
ändert ausschließlich die Prüfstelle im Testbild.

## Farbwahl-Fix im Browser (29.11.2026)

Beim vorbereitenden manuellen Social-Schutzbereich-Test
meldete der Browser beim eingeblendeten Firmenfarbwähler
`TypeError: Failed to fetch dynamically imported module:
…/static/js/ColorPicker…js`. Dadurch wurde die Farbwahl
nicht gerendert, obwohl `Modern (linksbündig)` und die
Checkbox für Firmenfarben bereits auswählbar waren.
Das ist ein Fehler beim Laden einer Streamlit-Frontend-
Komponente, **kein Fehler im vom Nutzer ausgewählten Farbwert
und noch keine Abnahme des Social-Reel-MP4**.

Nur in der geschützten `staging_app.py`:
- Der dynamisch importierte `st.color_picker` wird
  **nicht mehr verwendet**.
- Stattdessen reguläre `st.selectbox` mit voreingestellten
  Firmenfarben **Dunkelblau `#245582`**, Rot `#AD2436`,
  Gold `#F0C020`, Dunkelgrün `#146B55`.
- Mit `Eigene Farbe (HEX-Code)` kann weiterhin ein
  beliebiger sechsstelliger `#RRGGBB`-Code über ein
  normales Texteingabefeld gewählt werden.
- Alle Farbwerte werden durch die vorhandene sichere
  Funktion `normalize_brand_color` geprüft. Ungültige
  Farben zeigen eine verständliche Meldung und
  **deaktivieren den Render-Button**.
- Der Farbwert bzw. bei ungültiger Eingabe ein
  eigener Fehlerwert fließt in die Signatur ein,
  damit vorherige MP4-Vorschauen nicht als aktuell
  erscheinen. Die Farbflächen im gerenderten MP4,
  Kontrastwahl, Logo und Social-Schutzzone bleiben
  unverändert.
- Neues Label für den Browser-Nachtest:
  **`Farbwahl-Fix 1 | 2026-11-29`**.

Drei zusätzliche Regressionstests prüfen die Entfernung
des problematischen Widgets, sichere vordefinierte HEX-
Farben, eigenes HEX-Feld und Blockierung ungültiger Werte.
**GitHub-CI am 29.11.2026 erfolgreich:** insgesamt
**191 von 191 Tests grün**, einschließlich der drei
Regressionstests. Push-Lauf `46273013114`
und PR-Lauf `46273017570` (Commit `aa1ee1e2`):
Unit-Tests und die Staging-Abhängigkeitsprüfungen für
Python 3.12 und 3.13 erfolgreich.
**Manueller Browser-Nachtest des behobenen Widgets noch offen.**

## Browser-Abnahme noch offen

- [x] Schutzbereich im FFmpeg-Export und sichere Platzierung
- [x] Schalter in Test-App, Default ein, Cache-Signatur
- [x] Automatisierte Tests angelegt
- [x] GitHub CI: 188/188 Tests und Python 3.12/3.13 grün
- [ ] **Echter Nutzer-MP4-Test:** Geschützte Streamlit-App
      rebooten; oben `Farbwahl-Fix 1 | 2026-11-29`
      prüfen. Bestehende zwei Landschaftsclips mit
      gespeichertem Vorschau-JSON ohne neue KI laden,
      Modern, Blau `#245582`, Titel
      `Bergstraßen entdecken`, Schlusszeile
      `Mehr entdecken`, DEMO-PNG, 0,5-s-Fade,
      Schalter für den Schutzbereich **ein**.
      Exportierte MP4 im Chat bereitstellen.
      Wir prüfen Bildpositionen und die **132 Frames**.
- [ ] **Browser-Cache-Test:** Nach erfolgreichem
      Social-Export nur den Schutzbereich **ausschalten**,
      **ohne** neu zu exportieren. Alte Vorschau
      muss verschwinden.
- [ ] Auf mindestens einem echten Instagram- und
      TikTok-Gerät mit unterschiedlichen Captions
      und Anzeigenformaten ansehen; umfassende
      Produktions-/Verkaufsfreigabe steht weiter aus.

**F2-02 Brand Kit bleibt offen.** Auch dieser
Teilschritt ist kein öffentlicher Launch.


## Praxistest und Textpositions-Fix (29.11.2026)

**Beobachtung aus dem realen Nutzer-Test:** In der geschützten Staging-App
mit `Farbwahl-Fix 1` wurde das gespeicherte Analyse-JSON erneut verwendet;
aus zwei Landschaftsclips entstand lokal ein 6-s-Reel mit direktem Schnitt,
`Modern`, Firmenfarbe `#245582`, Anfangstitel
`Abenteuer auf zwei Rädern` und Schlusszeile
`Mehr Abenteuer entdecken`. Der Nutzer importierte die MP4 in den
**Instagram-Reel-Editor**; beide Texte waren dort sichtbar und lesbar,
ohne über den gezeigten Editor-Bedienelementen zu liegen.

**Visuelle Schwäche:** Der Anfangstitel lag bei den gezeigten
16:9-Quellen über der Grenze zwischen dem unscharfen oberen Hintergrund
und dem scharfen Bild. Die Schlusszeile lag bereits im scharfen Bildbereich.
Der Editor-Test ersetzt keine Abnahme im veröffentlichten Reel, und
**TikTok ist weiterhin nicht getestet**.

**Gezielter Fix nur im Feature-Branch:**
- Im Social-Modus Titelposition `Klassisch: y=350` (vorher 272),
  `Modern: y=355` (vorher 285). Der 10-px-Textboxrand beginnt damit
  bei typischen 16:9-Quellen unter der scharfen Bildoberkante von
  ungefähr 328 px im 540×960-Export.
- Schlusszeilenpositionen `600-text_h` bzw. `595-text_h`,
  Logo `(72,152)`, Schriftgrößen, Firmenfarben, Audio, Übergänge,
  Ausgabeformat und Social-Seitenabstände bleiben unverändert.
- Ohne Social-Modus bleiben alle älteren Titel-/CTA-Positionen
  pixelgenau unverändert (Abwärtskompatibilität).
- Neue Regression: selbst die längste erlaubte, breit umbrochene
  Titelzeile passt bei 16:9 in den geschützten scharfen Bildbereich;
  bestehende echte FFmpeg-Tests prüfen die veränderten Pixelpositionen
  und die vorherige, jetzt freie Bildstelle.
- Version in der geschützten Test-App:
  **`Social-Titelposition 1 | 2026-11-29`**.
- Die Umpositionierung erfolgt beim lokalen FFmpeg-Export **ohne neue
  OpenAI-Anfrage und ohne zusätzliche KI-Analyse**. Ein erneuter
  Reel-Export ist erforderlich; ein bereits exportiertes MP4 ändert
  sich nicht rückwirkend.

**Bewusste Grenze:** Bei extrem breiten oder ungewöhnlich beschnittenen
Quellvideos kann der scharfe Bildbereich kleiner als bei 16:9 sein.
Keine pauschale Garantie für jedes Seitenverhältnis bzw. jede
Instagram-/TikTok-Oberfläche. Vor Veröffentlichung in der Plattform
prüfen. Ein geometrisch adaptives Layout pro Quellformat bleibt ein
separater, späterer Verbesserungsschritt.

**Automatische Abnahme des Code-Commits `c59de4ca` erfolgreich:**
GitHub-Actions-Lauf [`46275314097`](https://github.com/xElisao/ReelApp/actions/runs/46275314097)
meldete **192/192 Tests grün**, einschließlich echter FFmpeg-Exporte,
sowie erfolgreiche Staging-Abhängigkeitsprüfungen mit Python 3.12 und
3.13. Die 191 früheren Tests gehörten zum vorherigen Farbwahl-Fix;
der zusätzliche 192. Test deckt die neue Position im scharfen 16:9-Bild ab.

**Manueller Nachtest noch offen:** Geschützte Test-App rebooten,
`Social-Titelposition 1 | 2026-11-29` prüfen und das gespeicherte
Reel mit den vorhandenen Vorschauclips erneut lokal exportieren.
Auch die tatsächliche veröffentlichte Instagram- und TikTok-Ansicht
ist nicht abschließend geprüft.


## Manuelle MP4-Abnahme der korrigierten Textposition (29.11.2026)

**Nutzer-Nachtest bestätigt:** Nach Reboot zeigte die geschützte Staging-Test-App
die Kennung `Social-Titelposition 1 | 2026-11-29`. Mit den vorhandenen
Landschafts-Vorschauclips wurde ein neues Reel als
`velocut_test_reel_9x16_blur_mute_cut_text_brand_modern_social (1).mp4`
lokal exportiert und im Chat zur Prüfung bereitgestellt. Dieses Video
wurde nicht in das öffentliche Repository übernommen.

**Unabhängige Medienprüfung der tatsächlichen MP4:**
- `ffprobe`: H.264, **540 × 960**, **24 fps**, **144 Frames**,
  **6,000000 Sekunden**, ausschließlich eine Videospur (ohne Ton).
- `ffmpeg` vollständige Dekodierung: **keine Fehlermeldung**.
- Frames bei **0,5 s** und **5,5 s** sowie weitere Stichproben
  untersucht. Die dunkelblaue Textfläche `#245582` und weiße Schrift
  sind in Titel und Schlusszeile sichtbar und gut lesbar.
- Vergleich der alten und neuen Brand/Modern/Social-Exporte mittels
  Einzelbildern und Farbpixelmessung:
  - Alter Anfangstitel: blaues Rechteck **y≈276–349**, überschneidet
    die obere Kante des scharfen 16:9-Videobildes bei **y≈328**.
  - Neuer Anfangstitel: blaues Rechteck **y≈345–419**, damit
    **vollständig im scharfen Bereich** bei diesem 16:9-Material.
  - Schlusszeile: blaues Rechteck **y≈530–603** in beiden Versionen,
    unverändert und innerhalb des scharfen Bereichs (bis **y≈632**).
  - Textflächen links (`x≈62` für den Titel) halten den rechten
    Social-UI-Bereich weiterhin frei.
- Es war **keine neue OpenAI-Analyse** erforderlich. Die Umpositionierung
  ist ein lokaler FFmpeg-Export aus vorhandenen Vorschauclips.

**Ergebnis: MANUELLE MP4-ABNAHME FÜR DIE 16:9-SOCIAL-TITELPOSITION
BESTANDEN.** Das beweist weder eine garantierte sichere Platzierung
in jeder Social-Media-App noch für alle anderen Quellseitenverhältnisse.
Ausstehend bleiben ein kontrollierter Test in der endgültigen
Instagram-Reel-Ansicht sowie TikTok mit realen Bedienelementen und
verschiedenen Caption-Längen. Die vorherige Instagram-Editor-Vorschau
war ein separater Test mit der alten Titelposition.

**Automatische Absicherung:** GitHub-Actions-Lauf
[`46275314097`](https://github.com/xElisao/ReelApp/actions/runs/46275314097)
für den implementierenden Commit `c59de4ca`:
**192/192 Tests erfolgreich**, Python 3.12 und 3.13 erfolgreich.
Keine Änderung an `main`, Stripe, Kundendaten oder API-Verbrauch.
