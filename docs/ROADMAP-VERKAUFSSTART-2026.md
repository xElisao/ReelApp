# VeloCut – Master-Checkliste bis zum ersten zahlenden Kunden

**Stand: 13. November 2026.** Gilt für den geschützten Entwicklungszweig
`feature/velocut-2-video-analysis`. Keine automatischen Änderungen an
`main` oder bestehenden Zahlungseinrichtungen.

## Produktthese

**Nicht** ein allgemeiner Videoeditor mit möglichst vielen Effekten.
**Sondern:** Aus Rohvideo in wenigen Schritten ein veröffentlichungsfertiges
Social-Media-Reel, mit nachvollziehbarer KI-Szenenauswahl und Feinschnitt
**ohne wiederholte KI-Kosten**.

**Arbeitshypothese für die erste Zielgruppe:** kleine Ferienunterkünfte,
Tourismusbetriebe und Hotels in der DACH-Region. Die Hypothese vor
großem Featureaufwand mit 10 Gesprächen und 5 Praxispiloten prüfen.
Spätere Segmente: Immobilien, lokale Dienstleister, Agenturen.

## Baseline / bereits bestätigt

- [x] Kostenpflichtige, inhaltlich-visuelle KI-Szenenanalyse (geschütztes Labor)
- [x] Shot-Grenzen-Prüfung, Auswahl und Ranking
- [x] Visuelle Timeline, manuelles Anpassen und Vorschau ohne neue KI-Kosten
- [x] 9:16-MP4-Export H.264 mit Blur- oder schwarzem Hintergrund
- [x] 2–3 Szenen, harte Schnitte oder 0,25/0,50/1,00-s-Crossfade
- [x] Optionaler Originalton und stummer Standardexport
- [x] Automatisierte Tests (167) sowie reale Nutzer-MP4-Exports aller drei Blenden

**Bisherige Laborgrenzen:** max. 3 Uploads, max. 60 Sekunden je Quellvideo,
max. 80 MB je Datei / 160 MB gesamt, Vorschau-/Reel-Export
540×960, max. 3 Szenen und 30 Sekunden Reel. Das ist **kein**
vollständiger kommerzieller Editor.

**Bestehendes `app.py` ist NICHT das neue Labor:** Enthält eine alte
14,99-€-Einmal-/„unbegrenzt“-Paywall mit einem
E-Mail-only-Pro-Login und lokaler SQLite-Datenbank.
Diesen Zahlungs- und Anmeldepfad nicht ungeprüft in den Verkauf übernehmen.

## Phase 0 – Entscheidungen und Risikosperren (vor externem Bezahlen)

- [ ] **P0-01 Marke/Name (Recherche begonnen 13.11.2026; Rechtsfreigabe ausständig):** Aktives Open-Source-KI-Videoschnittprojekt
  `open-ribbi/velocut` mit nahezu identischem Namen prüfen. Identische
  Schreibweise bedeutet noch nicht nachgewiesene Markenverletzung;
  Recherche in österreichischem Markenregister, TMview, EUIPO,
  Domains/Handelsnamen, ggf. juristische Freigabe oder neues Branding.
  **Abnahme:** eindeutiger Name mit dokumentierter Recherche; vor
  Logo, Anzeigen, Domainkauf, Markenanmeldung.
  **Recherchenotiz 13.11.2026:** Identische Produktbezeichnung bei
  `open-ribbi/velocut` bestätigt. Vorläufige Bewertung: hohe
  praktische Verwechslungsgefahr; juristische Bewertung offen.
  Amtliche Registerzugänge geprüft, aber keine abgeschlossene
  Suchabfrage zu identischen/ähnlichen Marken. Noch **nicht abhaken**.
  Arbeitsdokument: [PHASE17-NAME-MARKENRECHERCHE.md](PHASE17-NAME-MARKENRECHERCHE.md).

- [ ] **P0-02 Zahlungsrisiko:** Altes einmaliges „unbegrenztes“ Angebot
  (14,99 €) und E-Mail-only-Login nicht als neue Verkaufsbasis verwenden.
  Vor weiteren echten Zahlungen aktuellen Checkout, Altbestellungen,
  Leistungsversprechen und Verpflichtungen prüfen.
  **Abnahme:** klare Altbestands-/Migrationsentscheidung, keine
  unauthentifizierte fremde Kontenfreischaltung.
- [ ] **P0-03 Marktgespräche (Interviewleitfaden vorbereitet, noch 0/10):** 10 reale Gespräche mit der Startnische.
  Typische Rohvideos, Post-Häufigkeit, vorhandene Tools, Schmerz,
  Zahlungsbereitschaft, Datenschutzbedenken erfragen.
  **Abnahme:** mindestens fünf passende Pilotkandidaten und
  klare Top-3-Aufgaben; kein vorab unterstellter Product-Market-Fit.
  **Arbeitsmaterial:** [PHASE18-KUNDENVALIDIERUNG.md](PHASE18-KUNDENVALIDIERUNG.md)
  (Fragen, Pilotkriterien, Datenschutzgrenze und unverbindliche Namensideen).
  **Ergänzt 15.11.2026:**
  [PHASE20-WETTBEWERBSMATRIX-2026.md](PHASE20-WETTBEWERBSMATRIX-2026.md)
  mit OpusClip, Submagic, Reel-E, AutoReel, Kadapt, VideoMotion,
  Shorty und Reslate: **auch Immobilien-Rohvideo-KI ist kompetitiv**.
  Priorität für erste Demo: optionaler Titel/CTA und anschließend
  Branchenstory aus vorhandenen echten Szenen, ohne neue KI-Kosten.
  Weiterhin **keine** Kontakte und **keine** Zahlungsbereitschaft belegt.
  **Desk Research vom 13.11.2026 durchgeführt – ohne Outreach:**
  [PHASE19-DESK-RESEARCH-2026.md](PHASE19-DESK-RESEARCH-2026.md).
  Nachfrage- und Konkurrenzsignale vorhanden; Immobilienmakler und
  Immobilienfotografen vorläufig stärker als kleine Unterkünfte
  priorisiert. **Kaufbereitschaft nicht nachgewiesen;
  0/10 Interviews und keine zahlenden Piloten.**

- [ ] **P0-04 Hosting-Entscheidung:** Keine kommerzielle Verarbeitung
  personenbezogener Videos auf Streamlit **Community Cloud**; die
  Community-Cloud-Bedingungen untersagen personenbezogene Inhalte für
  kommerzielle Zwecke. Bezahltes Hosting mit passendem AVV/DPA,
  bevorzugt EU-Region wählen; Streamlit kann als Oberfläche zunächst
  weiterlaufen. **Abnahme:** Vertrags-/Datenschutzcheck und
  belastbarer Staging-/Produktionsbetrieb.
- [ ] **P0-05 Echte Kosten ermitteln:** OpenAI-Analyse je
  Quellvideominute, CPU/GPU-Renderzeit, Speichervolumen, Versand,
  Zahlungsgebühren und Support durch 20 Testjobs messen.
  **Abnahme:** Kosten pro zahlendem Nutzer/Export nachvollziehbar.

## Phase 1 – Unverzichtbare Technik für Fremdkunden (Verkaufsblocker)

- [ ] **T1-01 Ein Produkt:** KI-Labor und bisherige Live-App zu einem
  einheitlichen, getesteten Endnutzerablauf zusammenführen; kein
  paralleles „Legacy gegen 2.0“ für Käufer.
  **Abnahme:** Upload → Wunsch → Vorschläge → Feinschnitt → Export
  ohne JSON-Zwischenschritt oder Entwicklerpasswort.
- [ ] **T1-02 Sichere Konten:** individuelle Identitäten via
  passwortloser E-Mail-Link/OAuth und serverseitige Berechtigungsprüfung;
  niemals allein durch Angabe einer fremden Bezahl-E-Mail einloggen.
  **Abnahme:** zwei Testkonten können gegenseitig keine Videos,
  Rechnungen oder Exporte sehen.
- [ ] **T1-03 Sichere Videoablage:** private und isolierte Speicherung,
  Zugriffstoken, Größenlimits, temporäre Files, automatische Löschung,
  manueller Löschknopf und robuste Fehlerbereinigung.
  Keine sensiblen Videometadaten in Logs.
  **Abnahme:** Löschung funktioniert end-to-end und bleibt nach
  Prozessabbruch wirksam; kein öffentlicher Downloadlink.
- [ ] **T1-04 Belastbare Jobs:** Hintergrundverarbeitung/Jobqueue,
  Fortschritt, Retry, Abbruch, Timeout, verständliche Fehler.
  Gleichzeitig laufende Exporte begrenzen. **Abnahme:** Test mit
  fünf parallelen Kundenjobs ohne Datenvermischung/Absturz.
- [ ] **T1-05 Nutzungsbegrenzung:** erfasst analysierte Videominuten
  und Renderjobs, Kostenbudget, Rate-Limits, Missbrauchsschutz;
  keine „unbegrenzte KI“ ohne kalkulierte Fair-Use-Regel.
  **Abnahme:** hartes Monatsbudget und freundliche Fehlermeldung.
- [ ] **T1-06 Verkaufstaugliche Qualität:** Testexport mit 1080×1920
  (je nach Quelle und Kosten), H.264/AAC, 24/30 fps, klare
  Dateigrößen, Tonpegel, Safe Zones, sauberes MP4.
  **Abnahme:** Reels auf iOS/Android und TikTok/Instagram/YouTube
  manuell überprüft; 540×960 darf als Vorschau bleiben.
- [ ] **T1-07 Realistische Rohvideos:** Eingabegrenzen auf einen für
  die Startnische brauchbaren Wert erhöhen (Hypothese: 3–5 Minuten
  je Projekt, nach Lasttest), mehr als zwei Szenen unterstützen,
  variable Reel-Länge. **Abnahme:** 20–30 verschiedene echte
  Testvideos, quer/hochkant, wechselnde FPS/Audio/Codec,
  ohne stille Bild-/Tonverluste.
- [ ] **T1-08 Support & Zuverlässigkeit:** Statusseite,
  Testmonitoring, Fehlerkennungen ohne personenbezogene Daten,
  Support-E-Mail, Recovery-Playbook, Rechnungs-/Zugangsprobleme.
  **Abnahme:** Fehler reproduzierbar und ohne Kunden-Upload
  erneut prüfbar, sofern technisch möglich.

## Phase 2 – Was Kunden tatsächlich posten können (MVP-Differenzierung)

- [ ] **F2-01 Story-Modi:** „Ferienunterkunft präsentieren“,
  „Tourismus-Highlight“, „Produkt zeigen“: Ziel,
  gewünschte Länge, Tonalität. KI empfiehlt Hook → Highlights →
  Schlussbild; behauptet keine erfundenen Eigenschaften.
  **Abnahme:** Laien erhalten eine plausible Reihenfolge und
  können sie ohne neue Analyse ändern.
- [ ] **F2-02 Titel/CTA/Brand Kit (Teilfunktion umgesetzt 15.11.2026):** sichere Text-Ebenen, Logo,
  Farben, Schrift, Einstieg und Abspann, Social-Safe-Areas.
  **Abnahme:** tatsächlich veröffentlichbares Reel ohne
  Weiterbearbeitung in anderer Software.
  **Fortschritt:** Einstiegs- und CTA-Text optional in MP4 eingebettet;
  alle 172 automatisierten Tests erfolgreich, inkl. realem FFmpeg-Rendering.
  [PHASE21-REEL-TITEL-CTA.md](PHASE21-REEL-TITEL-CTA.md).
  **Logo-Overlay-1-Teilfunktion 15.11.2026 implementiert:**
  PNG-Upload (max. 2 MB, 2048×2048), lokale Bereinigung,
  platzsparendes Logo oben rechts über alle Szenen;
  176 automatische Tests erfolgreich, einschließlich
  echter FFmpeg-Exports mit Text, Fade und Originalton.
  [PHASE22-REEL-LOGO-OVERLAY.md](PHASE22-REEL-LOGO-OVERLAY.md).
  **Markenfarbe-1-Teilfunktion 15.11.2026 implementiert:**
  Optionaler HEX-Farbpicker für die Titel-/CTA-Hintergrundflächen,
  schwarze/weiße Schrift automatisch nach maximalem Kontrast,
  ohne Farbwahl weiterhin die alte transparente schwarze Fläche.
  Strenge HEX-Validierung gegen Filter-Injection, sichere lokale
  FFmpeg-Renderpipeline, Änderung der Farbe invalidiert die alte
  Reel-Cache-Signatur. **180/180 automatisierte Tests grün**,
  inklusive echter Cut-/Fade-MP4-Exporte mit Logo, Text und Ton,
  sowie Python 3.12/3.13 Staging-Abhängigkeiten.
  [PHASE23-MARKENFARBE-TEXT.md](PHASE23-MARKENFARBE-TEXT.md).
  **Designvorlagen-1-Teilfunktion 24.11.2026 implementiert:**
  Für Titel und Schlusszeile stehen jetzt `Klassisch (wie bisher)`
  und `Modern (linksbündig)` zur Auswahl. Klassisch ist
  unverändert der Standard; Modern verwendet feste sichere
  linksbündige Koordinaten, kleinere Textflächen und andere
  Abstände. Beide funktionieren mit Markenfarbe, DEMO-/Kunden-PNG-Logo,
  Schnitt/Fade und Originalton ohne zusätzliche KI.
  Die Designauswahl ist in der Reel-Cache-Signatur.
  **184/184 automatische Tests grün**, inklusive echter
  MP4-Renderings beider Designs mit Text, Farbe und Logo.
  [PHASE24-DESIGNVORLAGEN.md](PHASE24-DESIGNVORLAGEN.md).
  **Social-Schutzbereich-1-Teilfunktion 24.11.2026 implementiert:**
  Optionale Checkbox für eine konservative gemeinsame
  Instagram-Reels-/TikTok-Schutzzone für Text und PNG-Logo,
  **in der Streamlit-Test-App standardmäßig aktiv**.
  Meta empfiehlt für Reels ca. 14% oben, 35% unten und
  6% Seitenabstand; TikTok verweist auf variierende
  In-Feed-Safe-Zone-Dateien und eine rechts liegende
  Aktionsspalte. Auf 540×960 für unsere Laborversion
  gewählte gemeinsame Arbeitsfläche: **x=60..390,
  y=145..615**. Das Logo wandert bei aktiviertem
  Schutz nach links oben auf x=72/y=152, Titel
  darunter und CTA oberhalb der unteren App-Leisten.
  Pixelbasierter Textumbruch mit Pillow/DejaVu und
  festen FFmpeg-Koordinaten; klassisch/modern,
  Markenfarben, Fade/Audio bleiben kombinierbar.
  Streng validierter `safe_area_mode="off"|"social"`;
  alte Python-Aufrufer bleiben auf `"off"`,
  Änderungen im Editor invalidieren die Vorschau-
  und Download-Signatur. Kein KI-API-Aufruf.
  [PHASE25-SOCIAL-SAFE-AREA.md](PHASE25-SOCIAL-SAFE-AREA.md).
  **188/188 automatische Tests grün**, inklusive echter FFmpeg-
  Exporte (Klassisch/Modern, Markenfarbe, PNG-Logo, Fade,
  Originalton) und Testserver-Python 3.12/3.13.
  **Echter Nutzer-Browser-Test und Schutzmodus-Cache-Wechsel
  noch offen; keine universelle Plattformgarantie.**
  **Farbwahl-Staging-Fix vom 29.11.2026:** Beim
  Browser-Praxistest konnte das Streamlit-Frontend den
  `ColorPicker…js`-Baustein nicht dynamisch laden.
  Das problematische `st.color_picker` wurde deshalb
  durch eine reguläre Farbliste mit Dunkelblau `#245582`,
  Rot `#AD2436`, Gold und Dunkelgrün plus optionales
  eigenes HEX-Textfeld ersetzt. Strenge Validierung vor
  FFmpeg und sichere Cache-Signatur bleiben erhalten.
  Version `Farbwahl-Fix 1 | 2026-11-29` – realer
  Browser-Nachtest dieser Reparatur noch ausstehend.
  **Realer Nutzer-MP4-Test mit Design Modern am 24.11.2026
  bestanden:** Datei
  `velocut_test_reel_9x16_blur_mute_fade_050cs_text_brand_modern_logo.mp4`
  unabhängig geprüft: **5,500 s, 132 Frames, 24 fps, 540×960,
  H.264, ohne Ton**, fehlerfreier FFmpeg-Decode.
  16 Stichprobenframes und tatsächliches letztes Bild (Nr. 131)
  zeigen tiefer platzierten **linksbündigen** Titel/CTA,
  dunkelblaue Fläche `#245582` mit weißer lesbarer Schrift,
  Logo über gesamtes Reel und korrekten 0,5-s-Fade.
  **Browser-Cache-Test beim Wechsel Modern → Klassisch
  am 24.11.2026 bestanden:** Der Nutzer änderte ausschließlich
  die Designvorlage, ohne neu zu exportieren, und bestätigte
  ausdrücklich, dass die bisherige Modern-Videovorschau
  verschwand. **Designvorlagen-1-Teilfunktion abgenommen**;
  vollständiges F2-02-Brand-Kit bleibt weiterhin [ ].
  **Realer Browser-Praxistest Markenfarbe am 15.11.2026 bestanden:**
  echtes Nutzer-MP4 mit `#245582`, Titel/CTA, DEMO-Logo,
  0,5-s-Fade und unscharfem Hintergrund. Unabhängig geprüft:
  **5,500 s, 132 Frames, 24 fps, 540×960, H.264, stumm**;
  16 Einzelbilder bestätigen lesbare weiße Schrift auf blauen
  Titel-/CTA-Flächen, durchgehendes Logo und weiche Blende.
  **Browser-Cache-Test nach Farbänderung am 15.11.2026 bestanden:**
  Nach Wechsel von `#245582` zu `#AD2436` ohne erneutes
  Rendern bestätigte der Nutzer das Verschwinden der alten
  Videovorschau. **Markenfarbe-1-Teilfunktion praxisabgenommen.**
  Weiterführende Layout-/Schriftoptionen und Verkaufsfreigabe
  bleiben offen; vollständiges F2-02-Brand-Kit bleibt [ ].
  **Erster Logo-Browser-Export 15.11.2026 visuell bestanden:**
  0,5-s-Fade, Text und Logo durchgehend, aber wegen
  `shortest=1` beim geloopten PNG **nur 131 statt 132 Frames**
  (5,458333 statt 5,5 s). **Bugfix im Branch:** `shortest=0`
  mit Output-Gesamtdauer `-t`; 176 Tests inklusive **exakter
  Frameanzahl 144 bei Cut / 132 bei Fade** erneut grün.
  Version `Logo-Frame-Fix 1 | 2026-11-15`.
  **Korrigierter Benutzer-MP4-Nachtest am 15.11.2026 bestanden:**
  `velocut_test_reel_9x16_blur_mute_fade_050cs_text_logo (2).mp4`;
  **exakt 5,500 s / 132 Frames**, H.264, 540×960, 24 fps,
  vollständig fehlerfrei dekodierbar. Stichproben bestätigen
  durchgehend sichtbares DEMO-Logo, Titel am Anfang, CTA am Ende,
  weiche Überblendung und das wiederhergestellte Schlussframe.
  **Logo-/Text-/Fade-Teilfunktion praxisabgenommen.**
  **Logo-Entfernungs-Cachetest 15.11.2026 bestanden:**
  Nutzer entfernte nach dem Export das DEMO-Logo ohne
  erneutes Rendern und bestätigte, dass die alte Videovorschau
  verschwand. Logo-Ersatzwechsel nicht separat geprüft;
  vollständiges Brand Kit (Farben, Vorlagen, Layouts) offen.
  **Browser-Praxistest für Titel/CTA mit direktem Schnitt am
  15.11.2026 bestanden:** echtes Nutzer-MP4 6,0 s, 540×960, 24 fps;
  Titel zu Beginn, CTA am Schluss visuell bestätigt.
  **Zweiter Browser-Test 15.11.2026 ebenfalls bestanden:**
  Nutzer-MP4 mit Text + **0,50-s-Überblendung**, **5,500 s**,
  **540×960**, **24 fps**, **132 Frames**; sichtbare weiche
  Überlagerung der zwei Szenen, Anfangs- und Schlusstext korrekt.
  **Dritter Browser-Test am 15.11.2026 ebenfalls bestanden:**
  Nach Änderung des Titels zu `Traumhafte Bergstraßen`
  ohne erneuten Export bestätigte der Nutzer das Verschwinden
  der bisherigen Videovorschau (Cache-Signatur).
  **Text-Overlay-1-Teilfunktion abgenommen.**
  Offen bleiben Farb-Praxistest, weitere Brand-Kit-Optionen
  (Fonts, Vorlagen, Layouts), separater No-Text-Browsertest
  und die abschließende Verkaufsreife. **F2-02 bleibt [ ].**
- [ ] **F2-03 Untertitel optional:** Spracherkennung,
  Zeitmarken und leicht korrigierbare Captions, mindestens
  Deutsch und Englisch; Kosten transparent und
  abhängig von Nutzerbedarf. **Abnahme:** gut lesbare
  Untertitel und Korrektur vor Export.
- [ ] **F2-04 Drei Varianten aus einmaliger KI-Analyse:**
  „ruhig“, „schnell“, „informativ“, mit gespeicherter
  Analyse. **Abnahme:** keine erneute Vision-Abrechnung
  beim Wechsel zwischen Varianten.
- [ ] **F2-05 Smart Reframe:** optional statt Blur, Fokus auf
  Personen/Objekte bei 9:16; Fallback auf Vollbild/Blur,
  manuelle Korrektur. **Abnahme:** Hauptmotiv wird bei
  Kamerabewegungen nicht abgeschnitten.
- [ ] **F2-06 Erklärbare KI-Auswahl:** kurzer Grund für
  jedes Highlight („ruhige Kamerafahrt“, „schöner Einstieg“),
  einfache Alternativclips; **kein** unbelegtes Versprechen
  „viral garantiert“.

## Phase 3 – Recht, Verkauf & Betrieb (vor öffentlichem Launch)

- [ ] **R3-01 Unternehmen/Steuern:** passende österreichische
  Gewerbeberechtigung, SVS/Finanzamt, Rechnungen, mögliche
  Kleinunternehmerregelung, B2B/B2C, EU-OSS klären.
  55.000-€-Grenze der AT-Kleinunternehmerregelung und
  10.000-€-EU-Grenze für bestimmte elektronische B2C-Umsätze
  sind **unterschiedliche Regeln**, keine pauschale Befreiung.
  **Abnahme:** Steuerberatung bestätigt konkretes Modell.
- [ ] **R3-02 Datenschutz-Map:** Prozesse und Datenflüsse
  (Video-Uploads, Standbilder, KI-Anfragen, Accounts, Zahlung,
  Support, Logs), Rollen Verantwortlicher/Auftragsverarbeiter,
  Auftragsverarbeitungsverträge, Drittlandtransfers,
  Löschfristen, Auskunft/Löschung, Vorfallverfahren,
  Datenschutzinformationen, TOMs.
  **Abnahme:** Dokumentation, technische Löschung und
  anwendbare AVVs vor Fremdkunden-Uploads. OpenAI-API:
  Daten standardmäßig nicht fürs Training, Logs abhängig
  von Endpunkt/Vertrag gewöhnlich bis zu 30 Tage.
- [ ] **R3-03 Nutzer- und Urheberrechte:** AGB/Nutzungsrechte,
  Zusicherung für eigene Videos/Personen/Musik/Logos,
  Lösch-/Meldeverfahren, Lizenz für Fonts/Templates/Sounds,
  klare Haftungs- und Supportregelung.
  **Abnahme:** nur nachweislich lizenzierte Assets werden
  eingebaut. Keine Musikbibliothek ohne nötige Rechte.
- [ ] **R3-04 Verbraucherschutz:** Österreichisches Impressum,
  Leistungsbeschreibung, transparente Endpreise, AGB,
  Widerrufs-/Rücktrittsinformation, digitale
  Dienstleistungen/Downloads korrekt unterscheiden,
  Checkout-Bestätigung, Abo-Kündigung, Gewährleistung;
  neuer elektronischer Widerrufsbutton nach FAGG §13a
  seit **01.10.2026** in Österreich (für anwendbare
  B2C-Fernabsatzabschlüsse), in Deutschland seit 19.06.2026.
  Prüfen, wer bei einem Merchant-of-Record-Vertrieb der
  Endkunden-Vertragspartner ist und welcher Pfad die
  Pflicht konkret erfüllt. **Abnahme:** fachkundige Prüfung.
- [ ] **R3-05 KI-Regeln:** AI-Act-Pflichten anhand der
  tatsächlichen Funktionen und Rollen dokumentieren;
  bei bloß unterstützenden Standard-Edits i.d.R.
  keine automatische Deepfake-Pflicht unterstellen.
  Wenn synthetische/deepfakeähnliche Inhalte hinzukommen,
  Art. 50 erneut prüfen. KI-Einsatz transparent erklären.
- [ ] **R3-06 Softwarelizenzen:** FFmpeg-Build/Libx264 (GPL/LGPL),
  Fonts, OSS-Abhängigkeiten und Drittanbieter-APIs prüfen,
  Lizenzhinweise/Compliance dokumentieren.
  Hosted SaaS und verteiltes Binary getrennt bewerten.
- [ ] **R3-07 Barrierefreiheit & Cookies:** zugängliche
  Web-Oberfläche/Checkout; European Accessibility Act/
  österreichische Umsetzung inklusive möglicher
  Kleinstunternehmen-Ausnahmen klären. Keine unnötigen
  Tracking-Cookies ohne passende Rechtsgrundlage/Einwilligung.
- [ ] **R3-08 Checkout & Preise:** Start mit eigener Landingpage,
  Zahlungsabwicklung **Paddle oder Lemon Squeezy (MoR)** prüfen
  oder Stripe plus eigenständige Steuer-/Compliance-Prozesse.
  Abos/verbrauchsbasierte Kontingente statt einmalig
  unbegrenzter KI-Nutzung. **Preis-Hypothese:** Solo 19–29 €/Monat,
  Business 49–79 €/Monat; **erst nach Kostenmessung und
  Pilotinterviews festlegen**. Jahresrabatt später.
- [ ] **R3-09 Marke/Vertriebskanäle:** eigene Domain/Landingpage
  und Web-App als Hauptprodukt; persönliche DACH-Demos,
  Tourismusnetzwerke, Partneragenturen, YouTube-Shorts,
  Instagram-Demos. Nicht zuerst in App-Stores investieren.

## Phase 4 – Piloten und Verkauf (Go-/No-Go-Tore)

- [ ] **G4-01 Landingpage-Demo:** 30–60-s-Echt-Demo
  „Rohvideo → 3 publizierbare Reels“ ohne erfundene
  Leistungsversprechen; klarer Nutzen, Preis und Kontakt.
- [ ] **G4-02 Pilotgruppe:** 5–10 echte Nutzer (sichere,
  vertragskonforme Umgebung), jeweils min. 3 Projekte.
  Beobachten, wo Nutzer stocken und wie lange sie bis zum
  ersten publizierbaren Reel brauchen.
- [ ] **G4-03 Qualitäts-/Sicherheitsgate:** Erfolgsrate,
  Jobkosten, 5-Paralleljobs-Test, Audio/Bild-Synchronität,
  Supportabläufe, Löschtest, Rechte/Checkout-Rechtsprüfung;
  alle P0/T1/R3 Verkaufsblocker geschlossen.
- [ ] **G4-04 Zahlungsbereitschaft:** mindestens 3–5
  unabhängige Pilotbetriebe testen einen realen
  Preis bzw. verbindliche bezahlte Pilotvereinbarung
  (keine private personenbezogene Videoverarbeitung auf
  Community Cloud). Dokumentierter Kaufgrund.
- [ ] **G4-05 Soft Launch:** begrenzte zahlende Nutzer,
  kontingentierte KI-Minuten, Status-/Supportkanal,
  wöchentliche KPIs (Upload→Export, Kosten/Export,
  Aktivierung, Wiederkehrrate, Reklamationen).

## Nicht vor dem ersten Verkauf

- [ ] **Später:** direkte TikTok-/Instagram-Veröffentlichung
  (API-Freigaben/Berechtigungen), automatische Postingplanung,
  Voice-Over-Generator, Avatar-/Deepfake-Funktionen,
  riesige Musikkataloge, vollwertige Desktop-App.
  Erst nach belegter Kundennachfrage.

## Offizielle Referenzen / überprüfte Recherche

- Streamlit Community Cloud Nutzungsbedingungen:
  https://streamlit.io/terms-of-use
- Gleichnamiges Open-Source-Produkt:
  https://github.com/open-ribbi/velocut
- Österreichisches Patentamt Markenrecherche:
  https://www.patentamt.at/recherche/marken
- WKO Gewerbeanmeldung:
  https://www.wko.at/gruendung/gewerbeanmeldung
- WKO E-Commerce-Informationspflichten:
  https://www.wko.at/internetrecht/informationspflichten-nach-dem-e-commerce-gesetz--dem-unte
- WKO FAGG Widerrufsbutton ab 01.10.2026:
  https://www.wko.at/internetrecht/e-commerce-widerrufsbutton-webshop
- WKO Digitale Dienste Widerruf:
  https://www.wko.at/internetrecht/ruecktrittsrecht-bei-dienstleistungen-im-internet
- Österreichische USt EU OSS:
  https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/umsaetze-mit-auslandsbezug/Umsatzsteuer-One-Stop-Shop.html
- USP EU 10.000-€-Elektronikleistungen:
  https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/umsaetze-mit-auslandsbezug/grenzueberschreitende-dienstleistungen/elektronisch-erbrachte-dienstleistungen_telekommunikations_rundfunk--und-fernsehdienstleistungen.html
- Datenschutzbehörde (AT) Auftragsverarbeiterpflichten:
  https://dsb.gv.at/rechte-pflichten/ihre-pflichten-als-auftragsverarbeiterin
- OpenAI API data retention:
  https://developers.openai.com/api/docs/guides/your-data
- AI Act konsolidiert 2026, Art. 50:
  https://eur-lex.europa.eu/eli/reg/2024/1689
- FFmpeg Software-Lizenzen:
  https://www.ffmpeg.org/legal.html
- Paddle MoR:
  https://developer.paddle.com/get-started/how-paddle-works/
- Lemon Squeezy MoR:
  https://docs.lemonsqueezy.com/help/payments/sales-tax-vat
- EU Barrierefreiheit:
  https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/accessibility/index_en.htm

## Nächster Arbeitsschritt (genau einer je Gespräch)

**Stand 24.11.2026:** Designvorlagen-1-Test abgeschlossen.
Modern-MP4 mit 5,500 s / 132 Frames visuell erfolgreich;
Browser-Cache-Wechsel Modern → Klassisch vom Nutzer bestätigt.
**184/184 Tests grün.**

**Jetzt:** Geschützte Streamlit-App nach dem
Farbwahl-Frontend-Fix **rebooten** und Label
`Farbwahl-Fix 1 | 2026-11-29` bestätigen. Falls der
Browser alte Module zwischenspeichert, die Seite
anschließend hart neu laden (Strg+Umschalt+R).
Danach die bereits vorbereiteten Landschaftsclips,
Modern, Dunkelblau `#245582` über die neue Farbliste,
DEMO-Logo, 0,5-s-Fade und die bereits aktive Checkbox
`Texte und Logo vor App-Schaltflächen schützen` nutzen.
Ohne neue KI den MP4-Export vornehmen und zur
unabhängigen Bild-/Frameprüfung hochladen.
Anschließend den Cache-Test des Schutzmodus durchführen.

**Noch offen:** universelle Social-Safe-Area-Abnahme auf
echten Zielgeräten, das vollständige F2-02 Brand Kit
und sämtliche Produktions-/Verkaufsfreigaben.

**P0-01 Marken-/Namensfreigabe** bleibt für den öffentlichen
Verkaufsstart offen und darf nicht durch einen internen
Testlogo-Upload als abgeschlossen missverstanden werden.
