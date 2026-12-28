# Phase 34 – Vergleich echter Highlights aus mehreren Hotelvideos

**Stand:** 28.12.2026
**Branch:** `feature/velocut-2-video-analysis`; keine Aenderung an produktivem `main`.

## Warum dieser Schritt sinnvoll ist

Der erste echte VeloCut-End-to-End-Test war technisch erfolgreich:
Aus einer 26,5-s-Mixkit-Hotelzimmer-Kamerafahrt erkannte die KI
zwei passende Zeitfenster und lieferte ein valides 16-s-Reel
im Hochformat 1080 × 1920. **Inhaltliche Qualitaet / Highlight-
Auswahl waren dadurch kaum testbar:** Beide Sequenzen stammen aus
demselben ungeschnittenen Zimmer-Pan und der Anschluss wirkte
etwas abrupt. Der Betreiber hat zu Recht gefordert, **mehrere,
deutlich laengere und abwechslungsreiche Videos** fuer die
KI-Auswahl gegeneinander antreten zu lassen.

Das naechste sinnvolle Zwischenziel ist **ein kontrollierter
Multi-Clip-Qualitaetstest**: echte Originalclips von
verschiedenen Unterkunftsbereichen (Zimmer, Pool, Garten,
Terrasse, Restaurant etc.), eigener allgemeiner Zielwunsch
und ein abwechslungsreiches Reel mit mindestens zwei Quellen.
Das ist ein KI-/Schnitttest, **keine unabhängige
Marktvalidierung**.

## Implementierter Entwickler-Testmodus

- **1 bis 3 Quellvideos**, je **hoechstens 60 s**
  und **30 MiB**, zusammen maximal **75 MiB**.
  Damit sind insgesamt bis zu **drei Minuten
  Originalmaterial** in einem Analyseversuch moeglich.
- Vor jedem bezahlten Aufruf weiterhin **kostenfreie
  lokale Vorpruefung** der echten Videos, inklusive
  Dauer und grober Analysefensterzahl.
- Die Multi-Clip-Fensterplanung ist in
  `candidate_windows.generate_analysis_windows`
  vereinheitlicht und wird **identisch** durch
  `staging_preflight.inspect_videos` sowie
  `prototype_intent.analyze_files` genutzt:
  - 1–2 Videos: 8-s-Fenster, Schrittweite 6 s.
    Bei zwei 60-s-Videos maximal **20**
    Fenster/zu pruefende Bildzeitraeume.
  - 3 Videos: 8-s-Fenster, Schrittweite 7,5 s.
    Bei drei 60-s-Videos **8 pro Quelle,
    24 insgesamt**. Die Zeitachse jeder
    Quelle bleibt **ohne Zeitluecke** abgedeckt.
  - Drei niedriger aufgeloeste Standbilder je
    grobem Zeitfenster gehen in die
    Bildbewertungsanfragen; **keine
    kontinuierliche Videobewegungs-/Ton-Analyse**.
  - Eine separate Anfrage interpretiert den
    Textwunsch. Bei 3×60 Sekunden sind somit
    **bis zu 25 Modellanfragen** moeglich,
    ohne weitere optionale Verfeinerung.
    Der Modellverbrauch ist mit mehr Quellen
    hoeher als beim ersten 26,5-s-Clip.
- Zusaetzliche klare Unterkunftsmerkmale:
  `pool, garden, terrace, building, kitchen,
  bathroom`, neben `bedroom, interior,
  bed, window`. Die strikten JSON-Schemata
  und Verifizierungsregeln bleiben aktiv.
  Ein Tag bedeutet **nur sichtbarer Bildbeleg**,
  weder ein bestimmtes Hotel noch eine
  gewerbliche Empfehlung.
- `rank_for_goal` bevorzugt passende
  Bildmerkmale und beruecksichtigt bei
  Landschaftsstil unterschiedliche
  Kameraperspektiven. Eine Verteilung von
  Highlights ueber **alle** Quellen wird
  **nicht erzwungen**, damit irrelevante
  Clips nicht faelschlich gute Szenen
  vortaeuschen. Im folgenden Test muss
  geprueft werden, ob die ausgewaehlten
  Quellen genuegend Abwechslung liefern.
- Der fertige Reel-Export unterstuetzt
  bereits Videosegmente aus unterschiedlichen
  Quellvideos, jedoch im aktuellen UI
  **2–3 Szenen** je Reel.
- Buildkennung: **`Mehrvideo-KI 1 | 2026-12-28`**.

## Kostenschutz und Privatsphaere unveraendert

- Nur der **passwortgeschuetzte Entwicklerzugang**
  kann KI-Analyse anstossen, **nicht** der Pilotzugang.
  Streamlit auf Plattformebene privat.
- Nur wenn
  `STAGING_AI_SMOKE_TEST_ENABLED = true`
  serverseitig bewusst gesetzt ist und
  die ausdrueckliche Kosten-Checkbox
  aktiviert wurde, darf analysiert werden.
- Ein mit Lock geschuetzter **Startversuch
  pro laufendem Python-Prozess**, keine
  SDK-Retries, **keine Detailanalyse**.
  **Wichtig:** Dieser Prozessschutz
  wird nach Deploy/Reboot zurueckgesetzt
  und ist KEIN dauerhaftes Verbrauchslimit.
- Betreiber hat ein separates
  OpenAI-Testprojekt und einen eingeschraenkten
  API-Key mit nominalen **5 USD monatlichen,
  durchgesetzten Limits** eingerichtet.
  Harte Limits koennen wegen verzogerter
  Verarbeitung ueberschritten werden.
  Das ist kein absoluter Euro-Kostendeckel.
- Ein Test mit bis zu 25 API-Aufrufen
  **darf nicht ohne erneute bewusst
  erteilte Kostenfreigabe gestartet werden**.
  Nach jeder erfolgreichen Analyse
  Ergebnis-JSON sofort sichern und
  Vorschauen/Rendern nur noch lokal
  ohne neue API-Anfragen durchfuehren.
- Keine API-Aufrufe durch die
  Implementierung oder Offline-Tests.
  Keine geheimen Keys, Nutzer-Videos,
  echten JSON-Berichte oder
  mp4-Exports in GitHub.

## Naechster realistischer Test

1. Drei **explizit frei lizenzierte** Testvideos
   aus unterschiedlichen Bereichen suchen
   und Lizenz pro Clip dokumentieren,
   bevorzugt 25–60 s / je maximal 30 MiB.
   Keine personenbezogenen oder
   vertraulichen Hotel-/Gaesteaufnahmen.
2. Video 1: Hotelzimmer; Video 2:
   Pool/Terrasse; Video 3: Garten/
   Umgebung oder Bad/Kueche.
3. Entwicklermodus: lokale Pruefung
   der drei Originale inklusive
   Anzahl geplanter Bildanalysefenster.
4. Einmalig bezahlte KI-Analyse
   mit eigenem Wunsch:
   „Waehle aus diesen Aufnahmen
   abwechslungsreiche, ansprechende
   Perspektiven einer Ferienunterkunft,
   bevorzugt Zimmer, Pool und Garten,
   ohne Wiederholung fast gleicher Bilder.“
5. Analysen nach **Relevanz**, **Quellenmix**,
   **tatsaechlicher Motiverkennung**,
   **Schnittanschluessen** und
   **Exportqualitaet** durch die
   tatsaechlichen Dateien bewerten.
6. Ein 15–25-s-Reel aus 2–3
   belegten Szenen erstellen.
   Keine Erfindung fehlender Bereiche.
7. Wenn das klappt: Multi-Minuten-Rohmaterial
   (z. B. einzelne Videos von 2–5 Minuten)
   als **separate technische Phase**.
   Das braucht eine effizientere lokale
   Vorselektion (Schnittwechsel,
   Duplikate, Bildqualitaet,
   zeitliche Abdeckung), ehe man
   grenzenlos viele kostentraechtige
   Modellaufrufe macht.

## Noch nicht behaupten

Ein einzelner bisher getesteter Kamera-Pan beweist
keine professionelle Highlight-Automatik.
Die neue Version muss anhand **realer unterschiedlicher
Quellvideos** erst bestaetigen, dass sie sinnvolle,
abwechslungsreiche Ausschnitte vorschlaegt.
Die grobe Zeitfenster-KI erkennt
keine exakten bewegungsabhaengigen
Schnittzeitpunkte, Musik oder Dialoge.
Der Export ist noch kein
nahezu unbegrenzter Multi-Minuten-Editor.


## CI-Abnahme (28.12.2026)

Nach der Erweiterung der Testoberfläche und der identischen,
kostenbewussten Vorprüfungs-/Pipeline-Fensterplanung wurde
[Commit `76d95987`](https://github.com/xElisao/ReelApp/commit/76d95987af238df6aa668df4365ce69d814a1131)
im [GitHub-Actions-Lauf `52295469548`](https://github.com/xElisao/ReelApp/actions/runs/52295469548)
erfolgreich geprüft:

- **260/260 Offline-Unit-Tests erfolgreich.**
- Staging-Abhängigkeitschecks Python **3.12 und 3.13 erfolgreich**.
- Die neuen Tests kontrollieren vollständige, lückenlose
  8-s-Zeitfensterabdeckung bei drei 60-s-Quellvideos,
  exakt 24 Fenster, gemeinsames Scheduling von
  Preflight und Pipeline, 1–3 Videos,
  60-s-/30-MiB-/75-MiB-Grenzen, ein
  KI-Versuch je Prozess und verschiedene
  Unterkunfts-Motive in simulierten Berichten.
- **Noch nicht durch echten 3-Video-Upload bzw.
  kostenpflichtigen KI-Aufruf validiert.**
- Der erste echte einzelne KI-Reel-Export bleibt
  der zuletzt praktisch bestätigte Videoerfolg.
- Der Betreiber soll als nächstes im
  Entwicklerzugang nur die Buildkennung
  **`Mehrvideo-KI 1 | 2026-12-28`** prüfen.
  **Noch keine weitere KI-Analyse starten:**
  Das Deployment kann den prozesslokalen
  einmaligen KI-Versuchszähler zurücksetzen;
  für den nächsten Test werden vorher geeignete
  und lizenzierte Videos beschafft und die
  Ausgaben ausdrücklich neu freigegeben.
