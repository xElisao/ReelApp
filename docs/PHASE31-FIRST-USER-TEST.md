# Phase 31 – Erster unabhängiger Bedienungstest (1 Person)

**Stand:** 25.12.2026 · Plan, noch keine externe Einladung erfolgt
**Branch:** `feature/velocut-2-video-analysis`; `main` / Stripe bleiben unberührt.

## Ziel und Geltungsbereich

Ein freiwilliger Test mit einer Person, die VeloCut noch nie genutzt
hat, dient **nur** der Prüfung von Verständlichkeit, Bedienbarkeit und
Reel-Export ohne Anleitung. Verwandte oder Bekannte sind dafür geeignet,
sofern die Beziehung offengelegt und mögliche Höflichkeitsantworten
kritisch betrachtet werden.

**Nicht untersucht** werden in diesem Test:
- Die Qualität der automatischen KI-Szenenerkennung
  (die Zeitfenster der Hoteldemo wurden manuell festgelegt).
- Nachfrage oder Zahlungsbereitschaft realer Hotelkunden.
- Der vollständige Ablauf „eigenes Hotelvideo hochladen →
  selbstständig von der KI analysieren lassen“.
- Die Eignung von VeloCut für Produktionsbetrieb oder öffentliche Freigabe.

## Vorbereitung vor jeder Einladung

**Noch offen, nicht stillschweigend als erledigt behandeln:**

1. Hosting-/Datenschutzrahmen der geschützten Streamlit-App prüfen
   (wo Videodaten technisch verarbeitet werden, Aufbewahrung,
   Zugriff, Informationspflichten). Keine echten Personen-/Kundenvideos,
   vertraulichen Betriebsdaten oder anderen sensitiven Daten verwenden.
2. Prüfen, wie die Pexels-Lizenz auf die konkrete begrenzte
   Testverwendung anzuwenden ist. Originalseite:
   https://www.pexels.com/video/view-of-a-hotel-room-5498751/
   Lizenz: https://www.pexels.com/license/
   Kein suggeriertes Endorsement durch abgebildetes Hotel/Marken.
3. Ein **neues** individuelles starkes Secret
   `STAGING_PILOT_PASSWORD_1` (mind. 20 Zeichen)
   ausschließlich über Streamlit Secrets setzen; nie ins Repo,
   nie in Screenshots oder an uns senden. Der frühere Pilotplatz
   wurde nach erfolgreichem Widerruf deaktiviert. Getrennter
   Entwicklerzugang `STAGING_ACCESS_PASSWORD` bleibt privat.
4. App auf `feature/velocut-2-video-analysis` bereitstellen;
   am besten vor externer Einladung im privaten Fenster nochmals
   die Demo-Anmeldung/Vorschau prüfen. Kein Analysebutton im
   Pilotmodus, kein OpenAI-Aufruf.
5. Die **exakt geprüfte** MP4 (SHA-256:
   `a7b1f97bae4860f00aca5c1472bf19b9f2eec3b37e7cd0a1f96abd81ff9c37cb`)
   und `demo/hotel_pexels_5498751.json` privat für die
   Testperson bereitstellen. Die Hash-Prüfung akzeptiert
   **nicht** beliebige Pexels-Auflösungen. Keine großen
   Medien in GitHub Issues/Commits.
6. Die Person vorab freiwillig informieren: unfertige
   Testsoftware, manuell vorbereitete Hotel-Szenen,
   keine automatische KI-Analyse, Art und Zweck der
   temporären Videoverarbeitung, freiwillige Rückmeldung,
   Abbruch jederzeit möglich. Keine automatische Speicherung
   des Feedbacks durch VeloCut; Datei wird nur durch
   bewusstes Herunterladen weitergegeben.
7. Testperson soll die Daten und das Passwort **nicht**
   weitergeben; nach dem Test Secret entfernen,
   App rebooten und aktive Sitzung per Reload sperren.

## Kurze Einladung (erst nach Freigabe der Vorbereitung)

> Ich entwickle eine kleine Testversion für das Erstellen von
> Hochkant-Videos. Könntest du sie einmal 10 Minuten **freiwillig**
> ausprobieren? Es geht nur darum, ob die Bedienung verständlich ist.
> Die zwei Hotel-Ausschnitte sind bereits **manuell** ausgewählt;
> eine automatische KI-Analyse wird hier nicht getestet.
> Du kannst jederzeit abbrechen. Ich würde dich danach nur um
> ehrliches Feedback bitten. Du musst nichts bezahlen und
> keine eigenen Videos hochladen.

Den geschützten Link und das individuelle Passwort **getrennt**
an genau die eingeladene Person geben, erst nachdem alles
oben geprüft ist. Kein öffentliches Posten von Zugangsdaten.

## Testskript – 10 Minuten, möglichst ohne Hilfestellung

**Vor dem Start (1 Minute):** Unverbindlich erklären:
„Wir testen die Oberfläche, nicht dich; es gibt keine falschen
Antworten. Bitte sag laut, wenn etwas unklar ist. Du kannst abbrechen.“
Eingabe desselben vorbereiteten Pexels-Videos und Demo-JSON
ist Aufgabe des Tests; beide Dateien werden der Person
vorab bereitgestellt.

**Eigentliche Aufgabe (6–7 Minuten):**

> Verwende die bereitgestellte Hotelaufnahme und die
> zugehörige Demo-JSON. Stelle daraus ein kurzes
> Hochkantvideo mit zwei Ausschnitten her.
> Versuche eine Full-HD-Version (1080×1920), ohne Ton,
> mit einem kurzen Titel am Anfang und einer
> Schlusszeile am Ende zu erstellen. Lade das fertige
> Reel herunter. Es ist kein echter Hotel-Werbeauftrag.

Die Testperson soll Menü-/Schaltflächennamen selbst suchen.
Der Moderator darf erklären, **was** gewünscht ist, aber
nicht automatisch **wo** geklickt werden muss.
Bei festgefahrenen Schritten minimal helfen und notieren,
dass Hilfe nötig war. Auf keinen Fall auf den KI-Analysebutton
hinweisen oder mit dem privaten Entwicklerpasswort anmelden.

**Abschluss (2 Minuten):** Freiwilligen Markttest öffnen;
der Nutzer darf Fragen ehrlich beantworten und die JSON
freiwillig an den Betreiber übergeben. Die Bewertung
„Szenenauswahl“ ist **nicht** als KI-Leistungsbewertung
auszuwerten. Zusätzlich kurz fragen:
„Was war am schwierigsten?“, „Was hätte gefehlt?“,
„Würdest du so etwas selbst nutzen, falls du Videos
für einen Betrieb erstellen müsstest – warum?“
Keine Antworten vorgeben.

## Minimaler Ergebnisbericht (nur intern, datensparsam)

Ohne Namen, Kontaktdaten, Originalvideos oder Zugangsdaten
erfassen:

- Datum und Testtyp „bekannter Freiwilliger/Bedienung“.
- Aufgabe: abgeschlossen ohne Hilfe / mit Hilfe /
  nicht abgeschlossen.
- Benötigte Minuten (grobe Zeit).
- Wo war Hilfe erforderlich? (max. 2–3 Stichworte).
- Download der fertigen MP4: ja/nein.
- Verständlichkeit von Video- und JSON-Upload: ja/nein;
  von Exportoptionen: ja/nein.
- 1–3 konkrete Verbesserungswünsche.
- Feedback-JSON optional, nur mit bewusster Weitergabe.
- Antworten zu Zahlungsbereitschaft und Zielgruppe
  **nicht** in reale Hotellergebnisse umdeuten.

## Erfolgskriterium für diesen Test

Ein einzelner Test ist **kein Beweis für Marktfit**.
Nützliches Ergebnis ist bereits erreicht, wenn sichtbar wird,
ob jemand ohne unmittelbare Hilfe zur MP4 kommt
und welche zwei Bedienhürden zuerst entfernt werden sollten.
Erst danach gezielt mit echten Unterkunftsbetreibern und
deren eigenem, freigegebenem 20–60-Sekunden-Material
die **KI-Szenenauswahl** und den geschäftlichen Nutzen testen.

**Status:** Anleitung vorbereitet, keine Testperson eingeladen,
kein neues Secret gesetzt, keine Kosten ausgelöst.


## Vorbereitung am 26.12.2026 – Pilotpasswort

Der Betreiber meldete nach der Anleitung zur Streamlit-Secret-Konfiguration
mit **„hab ihc“**, dass ein neues individuelles Secret
`STAGING_PILOT_PASSWORD_1` eingetragen und gespeichert wurde.

**Status:** Einrichtung **nur durch Betreiber bestätigt**, noch nicht
in der laufenden App verifiziert; weder Wert noch Passwortlänge oder
Unterschied zum Entwicklerpasswort wurden durch uns ausgelesen.
Keine Zugangsdaten ins Repository übernommen.

Nächste Abnahme: geschützte Staging-App neu starten und im privaten
Browserfenster mit dem neu gesetzten Pilotpasswort anmelden.
Vor Einladung: prüfen, dass Entwickler-KI-Analyse nicht zugänglich ist,
Video+Demo-JSON korrekt funktionieren und Datenschutz-/Hostinghinweise
für die Testperson bereitliegen. Noch keine Einladung versendet.


## Pilot-Login-Abnahme am 26.12.2026

Nach Setzen des neuen `STAGING_PILOT_PASSWORD_1`-Secrets und
dem Neustart der geschützten Streamlit-Test-App hat sich der Betreiber
im privaten Browserfenster mit dem neuen Pilotpasswort angemeldet
und mit **„eingeloggt“** den erfolgreichen Zugriff bestätigt.

**Status:** neuer Pilot-Login durch Betreiber bestätigt, aber
**noch keine vollständige Rechteprüfung des neuen Zugangs**:
Es muss im selben privaten Fenster ausdrücklich kontrolliert werden,
dass die kostenpflichtige Schaltfläche
`🤖 Inhalt und Wunsch analysieren` **nicht sichtbar**
ist und die Oberfläche nur den eingeschränkten Pilotmodus bietet.
Im Anschluss folgen gegebenenfalls weitere Abnahmechecks und
die Datenschutz-/Hostingfreigabe. Die Testperson hat bislang
keinen Link und keine Zugangsdaten erhalten.

Es wurde kein Passwort oder anderes Secret in GitHub gespeichert.


## Neue Pilotrolle: manuelle Rechteprüfung am 26.12.2026

Nach dem erfolgreichen Login mit dem neu gesetzten individuellen
Pilottestpasswort wurde der Betreiber ausdrücklich gebeten,
im privaten Browserfenster den Hinweis
**„Eingeladener Pilotmodus ohne KI-Kosten“** und die
**Abwesenheit** der Schaltfläche **„🤖 Inhalt und Wunsch analysieren“**
zu kontrollieren. Die Rückmeldung lautete **„passt“**.

**Ergebnis:** Manuelle, vom Betreiber bestätigte Rollenprüfung
bestanden: Hinweis auf den eingeschränkten Pilotmodus sichtbar,
kostenpflichtige KI-Analyse-Schaltfläche nicht sichtbar.
Keine unabhängige Browser-/Serverprüfung; Passwörter/Secrets
wurden nicht eingesehen und werden nicht gespeichert.

**Vor einer Einladung weiter offen:**
- mit **genau diesem neu eingerichteten Pilotzugang** den Import
  der verifizierten Pexels-MP4 und der manuellen Hoteldemo-JSON
  und den Download des fertigen Reels stichprobenartig prüfen;
- Hosting, datensparsame Nutzung und freiwillige Information der
  Person vorab absichern;
- nur die geprüfte Pexels-Demo verwenden, keine vertraulichen
  oder personenbezogenen Originalvideos hochladen;
- Tester ausdrücklich darauf hinweisen, dass die beiden
  Szenen **manuell**, nicht durch KI, ausgewählt wurden.
Noch keine externe Person eingeladen.


## Pilotrolle: Hotel-Demo-Import am 26.12.2026

Im **neu eingerichteten, eingeschränkten Pilotzugang** wurde
nach bestätigtem Login und bestandener manueller Rechteprüfung
die zuvor verifizierte Pexels-MP4 hochgeladen. Auf die
Anweisung, das zugehörige `hotel_pexels_5498751.json`
auszuwählen, die Quellzuordnung zu bestätigen und die
Vorschau zu erstellen, antwortete der Betreiber mit
**„sichtbar“**. Dies gilt als **nutzerbestätigter
Browser-Smoke-Test für den JSON-Import und die Anzeige
der zwei manuell vorbereiteten Vorschau-Szenen**.

Dies ist noch keine unabhängige Browser- oder Serverprüfung.
Die Ausschnitte sind ausdrücklich **keine KI-Auswahl**,
und es wurde nicht zur Nutzung des Analysebuttons
aufgefordert. Ein erfolgreicher Reel-Export mit dieser
**neuen Pilotrolle** ist noch zu prüfen.

**Nächster Test:** beide Szenen aufnehmen, stummen
9:16-Full-HD-Export direkt aus der Originaldatei
starten und überprüfen, ob eine abspielbare MP4 erzeugt
wird. Vor externer Einladung bleiben Hosting-/
Datenschutzprüfung und verständliche Testinformationen
offen. Noch keine Testperson eingeladen.


## Pilotrolle: Reel-Export am 26.12.2026

Nach erfolgreicher Anmeldung im neu eingerichteten Pilotzugang,
manueller Kontrolle der fehlenden KI-Analysefunktion und
bestätigter Anzeige beider Hotel-Demo-Vorschauen wurde der
Betreiber aufgefordert, beide Ausschnitte als **stummes
1080×1920-Reel (9:16) direkt aus der Originaldatei**
zu exportieren. Seine Rückmeldung war **„fertig“**.

**Status:** Reel-Erstellung mit der neuen Pilotrolle
**durch den Betreiber bestätigt**. Die ausgegebene MP4 wurde
aus dieser neuen Pilot-Sitzung **nicht zusätzlich
zur unabhängigen Dateiprüfung hochgeladen**.
Die gleichen Exportfunktionen waren in der internen
Hotel-Demo mit tatsächlich untersuchten MP4-Dateien
bereits geprüft (siehe `docs/PHASE30-HOTEL-DEMO.md`).
Daraus folgt aber kein unabhängiger Nachweis für die
Datei aus der neuen Pilot-Sitzung.

**Abnahme bisher (neuer Pilotplatz):** Login,
ausgeblendeter kostenpflichtiger Analysebutton,
Import der geprüften Hotelaufnahme plus manueller
Demo-JSON, zwei sichtbare Vorschauen, Reel-Export:
alle vom Betreiber bestätigt.

**Noch nicht freigegeben:** Einladung einer
externen Testperson. Vorher ist mindestens der
Hosting-/Datenschutzrahmen der Videoverarbeitung
zu klären und der freiwillige Testhinweis
verständlich weiterzugeben. Keine Namen,
Testpasswörter, Rohvideos oder Feedback-Dateien
in GitHub speichern; kein realer Kundentest
durchgeführt.


## Hostingprüfung – Streamlit Community Cloud (26.12.2026)

Der Betreiber hat auf die explizite Frage, ob die
geschützte VeloCut-Test-App auf **Streamlit Community Cloud**
mit `.streamlit.app`-Adresse läuft, mit **„ja“**
geantwortet. Der Hostinganbieter ist damit laut Betreiber
**Streamlit Community Cloud (Snowflake)**; der konkrete
physische Serverstandort, die tatsächlichen
Streamlit-Freigabeeinstellungen und das
Datenschutz-/Löschkonzept sind **noch nicht bestätigt**.

Offizielle technische Grundlagen (Abruf 26.12.2026):
- Streamlit: „Share your app“:
  https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app
  – eine App kann **öffentlich und auffindbar** oder **privat
  nur für bestimmte Personen** sein; Privatsphäre wird separat
  unter App Settings → Sharing → „Who can view this app“ verwaltet.
  Das ist eine eigene Zugriffsschicht neben dem
  VeloCut-internen Pilotpasswort.
- Streamlit: „Trust and security“:
  https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/trust-and-security
  – HTTPS/TLS, Plattform-Sicherheitsmaßnahmen; Sicherheit wird
  als **gemeinsame Verantwortung** beschrieben.
- Streamlit: „Client-server architecture“:
  https://docs.streamlit.io/develop/concepts/architecture/architecture
  – hochgeladene Videos werden vom Server verarbeitet,
  nicht ausschließlich auf dem Gerät der Testperson.
- Snowflake/Streamlit-Datenschutzhinweise:
  https://discuss.streamlit.io/privacy
- Lizenz des ausschließlich verwendeten Testvideos:
  https://www.pexels.com/de-de/license/

### Vor einer externen Einladung: offene Punkte

1. **Jetzt prüfen:** App Settings → Sharing →
   „Who can view this app“; der Betreiber soll
   „**Only specific people can view this app**“
   oder „**This app is public and searchable**“
   ablesen. Ein App-eigenes Passwort macht die
   zugrundeliegende App nicht automatisch privat.
   Bei privater Cloud-Freigabe benötigt die eingeladene
   Person zusätzlich eine Streamlit-Einladung und ggf.
   einen eigenen Streamlit-/Google-Login oder E-Mail-Link.
2. Keine sensiblen oder personenbezogenen Originalvideos.
   Nur die bereits lizenzgeprüfte Pexels-MP4 verwenden.
3. Die Testperson **vorher informieren**, dass die MP4
   vorübergehend auf einem externen Streamlit-Server
   verarbeitet wird, dass kein automatischer
   kostenpflichtiger OpenAI-Analyseschritt verfügbar ist,
   dass die beiden Zeitfenster manuell gewählt sind,
   dass die freiwilligen Testantworten lokal als
   JSON heruntergeladen werden können und nicht
   ohne bewusstes Weitergeben an den Betreiber gelangen.
   Keine pauschale Löschfrist oder EU-Datenresidenz
   zusichern, solange nicht bestätigt.
4. Informierende Hinweise zu Verantwortlichem/Kontakt
   und Plattform-Datenschutzhinweisen vor einer
   tatsächlichen Einladung vervollständigen. Es handelt
   sich um eine schmale Funktionsprüfung, **keine
   formale rechtliche Freigabe**.
5. Nach Testabschluss individuelles Pilotsecret
   widerrufen und Streamlit-Viewerberechtigungen
   ggf. zurücknehmen.

**Status:** Hostinganbieter identifiziert,
**Cloud-Freigabemodus noch offen**; keine Einladung
an den Bekannten versendet.


## Streamlit-Freigabemodus – öffentlich bestätigt (26.12.2026)

Auf die konkrete Frage in **Settings → Sharing →
Who can view this app** gab der Betreiber den aktiven
Wert **„This app is public and searchable“** an.
Damit ist die Community-Cloud-Deployment-URL
**auf Plattformebene öffentlich erreichbar und
grundsätzlich für Suchmaschinen auffindbar**.
Die separate VeloCut-Passwortabfrage wurde zwar
zuvor als funktionsfähig getestet, ersetzt aber
nicht die Streamlit-Plattformfreigabe.

**Entscheidungsvorschlag für eine einzelne bekannte
Testperson:** Umstellung auf
**„Only specific people can view this app“**,
sofern im Workspace möglich. Streamlit erlaubt
nach Dokumentation nur **eine private App je Workspace**.
Erst danach gezielte Einladung der vorgesehenen
Person als **Viewer** (nicht GitHub-Entwickler),
inklusive Anmeldung via Google/Einmallink und
danach dem separaten Pilotpasswort.

Offizielle Dokumentation, 26.12.2026 geprüft:
- https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app
- https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app/indexability
- https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/trust-and-security

**Noch kein Wechsel bestätigt und keine Einladung
verschickt.** Zusätzlich vor der Einladung prüfen,
ob die Plattform-Viewer Zugriff auf Analytics
erhalten (insbesondere Analytics öffentlicher Apps
im selben Workspace), und die Datenschutzhinweise
zur vorübergehenden externen Verarbeitung des
Pexels-Testvideos fertigstellen. Es wurden
keine Passwörter oder E-Mail-Adressen eingecheckt.


## Streamlit-Cloud-Privatschaltung – Betreiber bestätigt (26.12.2026)

Der Betreiber hat nach der konkreten Anleitung, die Einstellung
**Settings → Sharing → Who can view this app** von
**„This app is public and searchable“** auf
**„Only specific people can view this app“** zu ändern,
mit **„privat“** geantwortet.

**Status:** Plattform-Privatschaltung **durch Betreiber bestätigt**,
nicht unabhängig anhand der Streamlit-Verwaltung oder eines
nicht autorisierten Browserzugriffs verifiziert. Die
VeloCut-interne Pilotpasswortabfrage ist eine **zweite,
getrennte Zugriffsschicht**.

**Nächste Abnahme:** In einem frischen, nicht bei Streamlit
angemeldeten privaten Browserfenster die Test-App-URL
öffnen. Vor Eingabe des VeloCut-Pilotpassworts sollte
die Streamlit-Viewer-Freigabe eine Anmeldung oder
Zugriffssperre verlangen. Keine Secret-Werte
oder Zugriffstokens in GitHub dokumentieren.
Vor Einladung eines externen Bekannten muss dieser
als Viewer in Streamlit berechtigt werden; danach
darf er lediglich das individuelle Pilotpasswort
erhalten, nie das Entwicklerpasswort.
Datenschutzhinweise und Nutzungsrechte sind
weiterhin vor Weitergabe des Links zu klären.


## Anonyme Zugriffssperre: „No access“ (26.12.2026)

Nach Umstellung der Streamlit-Community-Cloud-App auf
**„Only specific people can view this app“** wurde der
Betreiber aufgefordert, die VeloCut-App in einem neuen privaten
Browserfenster **ohne Anmeldung** aufzurufen. Er meldete
**„ja er schreibt: no access“**.

**Ergebnis:** Die vorgelagerte **Streamlit-Plattform-
Zugriffssperre** wurde damit in einer nicht angemeldeten
Browsersitzung **vom Betreiber praktisch bestätigt**.
Der Nutzer landete demnach nicht unmittelbar auf der
VeloCut-internen Passwortseite. Das ist ein manueller
Einzeltest, keine unabhängige Prüfung sämtlicher möglicher
Zugriffspfade. Das separate Pilotpasswort und die
ausgeblendete KI-Funktion waren bereits in einer vorherigen
berechtigten Sitzung getestet.

**Freigabestand:** Test-App laut Betreiber privat;
anonymer Zugriff durch Streamlit gesperrt. **Noch keine
Testperson freigegeben oder eingeladen.** Vor der
gezielten Streamlit-Viewer-Einladung müssen Kontaktdaten
nur direkt in Streamlit eingetragen und die Testperson
über Freiwilligkeit, den unfertigen Demo-Status,
manuell vorbereitete Szenen und die externe
Server-Verarbeitung des bereitgestellten Pexels-Clips
informiert werden. Kein Entwicklerpasswort weitergeben.
Nach dem Pilotversuch Viewer-Zugriff und
Pilotpasswort wieder entziehen.


## Erste freiwillige Testperson hat zugesagt (26.12.2026)

Der Betreiber hat seinen **Bruder** mit der informellen,
freiwilligen 10-Minuten-Testanfrage kontaktiert. Nach der
Rückmeldung **„ok danke hab ich er macht es“** gilt
eine **informelle Zusage** für einen reinen
Bedienungstest als vom Betreiber berichtet.
Dies ist **keine Durchführung** des Tests und
kein Einverständnis zu weitergehender Datenverarbeitung.

Die versendete Einladung beschreibt bereits:
- unfertige VeloCut-Testsoftware, ca. 10 Minuten;
- bereitgestelltes Hotelvideo, **manuell**
  vorbereitete Ausschnitte statt echter KI-Auswahl;
- geschützte Website mit Verarbeitung auf externem
  Streamlit-Server;
- keine eigenen Videos, Zahlungen oder
  Social-Media-Konten nötig;
- freiwillige Teilnahme und ehrliche Kritik.

**Nächster Schritt:** Nur für diese Person als
**Viewer** in den Einstellungen der bereits
auf „Only specific people can view this app“
gesetzten Streamlit-App eine E-Mail-Freigabe
erteilen. Die E-Mail-Adresse gehört **ausschließlich
in die Streamlit-Verwaltung**, nicht in den
GitHub-Verlauf und nicht in den Chat.
Streamlit schickt dem Viewer eine Einladungs-E-Mail;
der Viewer erhält dadurch Zugriff auf App-Analytics
dieser privaten App und auf Analytics öffentlicher
Apps im selben Workspace (laut Streamlit-Dokumentation).
Das separate VeloCut-Pilotpasswort danach nur
an diese Person weitergeben und für keine weiteren
Personen wiederverwenden.

Quellen zum aktuellen Freigabeablauf (26.12.2026):
https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app

**Noch offen:** Viewer-Einladung tatsächlich ausführen,
Viewer-Login testen, bereitgestellte Hotel-MP4 und
passendes Demo-JSON privat übermitteln, echte
Testdurchführung und anschließende Entfernung des
Viewers sowie Widerruf des Pilotpassworts.
Keine Namen/E-Mails/Passwörter/Videos ins Repo.


## Streamlit-Viewer-Einladung bestätigt (26.12.2026)

Nach der Anleitung, die E-Mail-Adresse der ersten freiwilligen
Testperson ausschließlich über **Settings → Sharing → Viewers**
der privaten Streamlit-Community-Cloud-App freizugeben,
bestätigte der Betreiber mit **„eingeladen“**,
dass die Viewer-Einladung eingerichtet wurde.

**Status:** Streamlit-Viewer-Freigabe **durch Betreiber bestätigt**,
nicht unabhängig anhand der Streamlit-Verwaltung oder des
Posteingangs des Viewers geprüft. Kein Kontakt, keine
E-Mail-Adresse, kein Passwort und kein Rohvideo im
Repository dokumentiert.

**Nächste Prüfung:** Die eingeladene Person öffnet den
App-Link über ihren eigenen Browser/Streamlit-Zugang
und prüft ausschließlich, ob sie durch die
**Streamlit-Plattform-Zugriffskontrolle** bis zur
separaten VeloCut-Passwortseite gelangt.
Das **individuelle Pilotpasswort noch nicht weitergeben**,
bis dieser erste Viewer-Zugriff bestätigt ist.
Die Testdateien und den transparenten Hinweis zur
externen Verarbeitung erst anschließend bereitstellen.
Die tatsächliche Testaufgabe wurde noch nicht begonnen.


## Externer Viewer: erster Handy-Zugriff blockiert (26.12.2026)

Die erste eingeladene Testperson (Bruder des Betreibers)
meldete beim Öffnen der privaten Streamlit-Test-App
**„No access“** auf dem Smartphone. Dies ist ein
**offener Zugriffsfehler**, **kein** erfolgreicher
Viewer-Test. Die vorgeschaltete Plattform-Zugriffskontrolle
verweigert den Zugriff noch vor dem VeloCut-Pilotpasswort.
Die Anwendung wird **nicht öffentlich geschaltet**,
das separate Pilotpasswort wurde bislang nicht für
den Test freigegeben.

**Erste gezielte Diagnose:** Die Testperson soll bei
Streamlit Community Cloud auf ihrem Smartphone mit
**genau derselben E-Mail-Adresse** angemeldet sein,
die der Betreiber in die Viewer-Liste aufgenommen hat.
Dann die App aus der Einladung erneut öffnen.
Ggf. in einem Browser mit mehreren Google-Konten
das korrekte Konto auswählen oder mit einem
einmaligen E-Mail-Code anmelden. Die E-Mail-Adresse
weder in GitHub noch in Chat übertragen.

Dokumentationsgrundlage, abgerufen am 26.12.2026:
https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app
https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/create-your-account

Bis der Viewer die **separate VeloCut-Passwortseite**
erreichen kann, **keine Zugangsdaten/Dateien versenden
und keinen Usability-Test beginnen**.


## Externer Viewer: VeloCut-Passwortseite erreicht (26.12.2026)

Nach der anfänglichen Meldung „No access“ konnte die eingeladene
Testperson über die Streamlit-Community-Cloud-Anmeldung die
private VeloCut-App öffnen. Der Betreiber meldete schließlich
„PW muss er nun eingeben“; damit wurde die **separate
VeloCut-Passwortseite auf dem Handy** erreicht.

**Status:** Streamlit-Viewer-Freigabe und Plattform-Login
durch Rückmeldung des Betreibers bestätigt. Das eigentliche
individuelle VeloCut-Pilotpasswort wurde bislang noch nicht
als erfolgreich getestet oder dokumentiert; es darf nur
direkt und privat an die eingeladene Person gehen.
Das Entwicklerpasswort darf keinesfalls geteilt werden.
Es wurden keine E-Mail-Adressen oder Zugangsdaten
im Repository gespeichert.

**Nächster Schritt:** Testperson erhält direkt vom Betreiber
nur das neue `STAGING_PILOT_PASSWORD_1`, meldet sich an,
bestätigt die Pilotansicht ohne KI-Analysefunktion und
bekommt das geprüfte Pexels-Video sowie die dazu
passende manuelle Demo-JSON. Noch keine unabhängige
Testdurchführung als abgeschlossen werten.


## Externer Pilot-Login auf Smartphone bestätigt (26.12.2026)

Nach erfolgreicher Viewer-Freigabe auf Streamlit Community Cloud
und Erreichen der VeloCut-eigenen Passwortseite meldete der Betreiber
**„er is drin“**. Dies gilt als **vom Betreiber bestätigter Login
des ersten eingeladenen freiwilligen Bedienungstesters im
eingeschränkten VeloCut-Pilotmodus** auf dem Smartphone.

**Abgrenzung:** Es ist noch **kein abgeschlossener Bedienungstest**
und noch kein Nachweis, dass Video- und JSON-Upload oder
der Reel-Export auf diesem Smartphone funktionieren. Der
Betreiber hat keine Screenshots, Zugangsdaten oder
personenbezogenen Testinformationen in GitHub hinterlegt.

Für den nächsten Schritt wurde das bereits unabhängig geprüfte
Originalvideo (Pexels 5498751; SHA-256
`a7b1f97bae4860f00aca5c1472bf19b9f2eec3b37e7cd0a1f96abd81ff9c37cb`)
mit der dazugehörigen manuellen JSON-Datei als ZIP mit genau
**zwei Dateien** zum privaten Weitergeben zusammengestellt.
Das Paket bleibt **außerhalb** des Repositories. Eine
abweichende MP4-Version kann wegen der Quellhashprüfung
nicht mit dem Demo-JSON importiert werden.

**Nächster Usability-Schritt:** Die Testperson erhält nur
diese beiden Beispieldateien und soll sie am Smartphone
selbst herunterladen und entpacken; Hindernisse dabei
als echten Usability-Befund notieren statt die
Aufgabe vollständig vorzuführen. Vorläufig
weder weitere Personen noch reale Kundenaufnahmen
einbeziehen; keine KI-Kosten auslösen.


## Testpaket beim Tester angekommen (26.12.2026)

Nach erfolgreichem Viewer- und Pilotlogin sowie Vorbereitung eines
privaten ZIP-Pakets mit der geprüften Hotel-MP4 und der manuellen
Demo-JSON meldete der Betreiber mit **„hat er“**, dass die erste
Testperson die zwei Dateien auf ihrem Smartphone hat.

**Status:** Bereitstellung durch Betreiber bestätigt, aber weder
Dateiintegrität noch Entpacken, Video-/JSON-Import, Reel-Export oder
Bearbeitungsdauer auf dem Smartphone unabhängig geprüft.

**Nächster Schritt:** dem Tester nur eine ergebnisorientierte
10-Minuten-Aufgabe stellen: mit bereitgestelltem Video und JSON
selbstständig zwei Szenen als 9:16-Reel (optional 1080p, stumm)
mit kurzem Titel und Schlusszeile exportieren. Keine
Klick-für-Klick-Anleitung geben. Bei Hürden nur minimale
Hilfe und nötige Hilfestellung notieren. **Keine KI-Analyse**;
die Szenen sind manuell vorbereitet. Kein Testfeedback oder
Kontaktinformationen im Repository speichern.


## Erster unabhängiger Smartphone-Test: Videohash passt nicht (26.12.2026)

Die erste eingeladene Testperson erreichte auf einem
**iPhone in Safari** die geschützte VeloCut-Test-App,
wählte eine Demo-JSON aus und bestätigte die
Zuordnung zum Originalvideo. Beim Versuch,
`🎞️ Vorschau aus gespeichertem Ergebnis erstellen`
auszuführen, erschien jedoch:

> Vorschau nicht möglich: Video und Demo-JSON passen
> nicht zusammen. Bitte exakt die bereits geprüfte
> Pexels-MP4 5498751 verwenden.

**Befund:** Der VeloCut-Demo-Import führt die
beabsichtigte SHA-256-Quellprüfung aus und weist
ein nicht passendes Video ab. **Ein technischer
Schutzmechanismus funktioniert; gleichzeitig ist dies
eine echte Bedienungshürde beim ersten unabhängigen
mobilen Test.** Die korrekte Videoauswahl aus dem
iOS-Dateisystem ist offenbar noch nicht sichergestellt.
Über die Ursache (z. B. WhatsApp-Komprimierung,
Fotoimport-Transkodierung, falsche Videoversion
oder Verwechslung beim Dateiupload) ist
**noch keine Entscheidung möglich**.

**Kontrollprüfung des vom Assistenten gelieferten
ZIP-Bündels am 26.12.2026:** Das ZIP enthält genau
zwei Dateien, nicht komprimiert und bytegenau passend:
- `5498751-uhd_3840_2160_25fps.mp4`,
  **13.549.438 Bytes**, SHA-256
  `a7b1f97bae4860f00aca5c1472bf19b9f2eec3b37e7cd0a1f96abd81ff9c37cb`;
- `velocut_hotel_demo_pexels_5498751.json`,
  **1.309 Bytes**, SHA-256
  `00678e09e41bed0d1ef97be836a9cd963d91d3dce61e67231f3012f19f94f358`.
Somit liegt **kein Verpackungs-/Zuordnungsfehler**
im bereitgestellten Testpaket vor.

**Nächster Versuch:** auf dem iPhone die ZIP-Datei
in der **Dateien-App** entpacken; bei der Videoauswahl
in Safari ausdrücklich **„Datei auswählen“ bzw.
„Durchsuchen“** und die MP4 aus dem entpackten
Ordner unter „Dateien“ wählen, **nicht** aus
„Fotomediathek“ und **nicht** eine separat als
Video über WhatsApp verschickte Variante.
Bisheriges Video im Streamlit-Uploader entfernen.
Original-JSON kann aus demselben Ordner bleiben.
Bei erneutem Fehler die genaue Videodateigröße
am iPhone prüfen oder den Fehler screenshotten,
aber kein Geheimnis und kein neues Originalvideo
im GitHub-Repository ablegen. Keine KI-Kosten.

**Status:** erster unabhängiger Bedienungstest
läuft; **nicht als abgeschlossen werten**.
Gerade diese Hürde zeigt möglichen Verbesserungsbedarf
bei iPhone-Dateiimport und Fehlermeldung. Das
technische Produkt muss später eine robustere
Dateiübernahme ohne stillen Quellwechsel bieten.


## Erster abgeschlossener externer Bedienungstest – 27.12.2026

**Teilnehmer:** eine freiwillig eingeladene, VeloCut-fremde
Privatperson aus dem persönlichen Umfeld des Betreibers.
**Gerät:** iPhone/Safari, private Streamlit-Viewer-Freigabe
plus separates Pilotpasswort. **Testmaterial:** manuell
vorbereitete Pexels-Hoteldemo (keine KI-Szenenerkennung).

Nach dem zuvor dokumentierten Hash-Konflikt am Smartphone
wurden eine fertige Reel-MP4 und der über den
VeloCut-Fragebogen heruntergeladene Feedback-JSON
tatsächlich im Chat bereitgestellt. Beide
wurden **unabhängig technisch geprüft**:

### Tatsächlich empfangene Reel-MP4

- MP4, 1.554.815 Bytes, **512 × 910 Pixel**,
  H.264 High Profile, `yuv420p`, **30 fps**,
  138 Frames, **4,600 s**; keine Audiospur.
- Vollständige FFmpeg-Dekodierung ohne Fehler.
- Im exportierten Film sichtbar: hochkant angeordneter
  Hotelzimmer-Clip mit weichgezeichnetem Hintergrund,
  Titel **„Classic Doppelbett“** am Anfang und
  später Blick auf Bett und Fenster.
- Keine eindeutige Schlusszeile/CTA in den
  geprüften Bildern sichtbar.
- Dies ist **nicht** die technisch erwartete
  1080 × 1920 / 24 fps-Datei, die bei vorherigen
  Betreiberexports direkt aus VeloCut vorlag.
  **Unklar:** Ob die Testperson eine niedrigere
  Exporteinstellung wählte oder das Teilen
  (z. B. WhatsApp) das Video erneut komprimierte,
  neu codierte oder kürzte. Die tatsächliche
  VeloCut-Exportqualität beim Tester ist **nicht
  unabhängig nachgewiesen**. Keine kausale
  Schuldzuweisung an VeloCut oder WhatsApp ohne
  Originaldatei.
- Die vom Tester übermittelte Videodatei wurde
  **nicht in GitHub** gespeichert.

### Empfangenes freiwilliges Feedback

Der vom Tester bereitgestellte JSON-Bericht
bestand **14/14 technische Schema-Prüfungen**
(Produkt-/Versionskennung, genaues Feldset,
Nutzergruppenauswahl, Abschlussstatus,
drei ganzzahlige Ratings 1–5, erlaubte
Test-/Preisantwort, Freitext-Länge,
Interpretationshinweis).

**Nur aggregierte, nicht identifizierende Auswertung:**
- Der interne Fragebogen weist **eine
  vollständig durchgeführte Aufgabe** aus.
- Subjektive Nützlichkeit und Szenenauswahl
  jeweils sehr positiv; einfache Bedienung
  positiv, mit erkennbarem Verbesserungsbedarf.
- Freitextwünsche: **kurze Anleitung**
  zu Ablauf und Funktionen; **Titelposition
  und Schriftgröße/-arten ändern**; zusätzlich
  **Musik, gesprochener Ton/Voiceover und
  animierte Übergänge**.
- Die Kaufabsicht ist **unverbindliche Selbstauskunft
  einer Privatperson aus dem Familienkreis**,
  kein reales Hotel-Kundensignal und keine Zahlung.
- Der Fragebogen markierte den Abschluss als
  **„ohne Hilfe“**, doch der dokumentierte
  Verlauf enthält **konkrete Hilfestellung**
  zur Streamlit-Anmeldung, zum ZIP-Entpacken
  und zur Auswahl der richtigen MP4
  nach einem Hash-Fehler.
  Deshalb den ersten Test **nicht** als
  uneingeschränkt selbstständige Erstnutzung
  zählen. Es gilt: Ergebnis erreicht,
  Bedienung mit Anleitung/Hilfe, persönliche
  Einschätzung weicht vom beobachteten Ablauf ab.
- Die Szenen waren **manuell** gewählt.
  Positives Szenenfeedback sagt nichts über
  die Qualität der automatischen KI-Auswahl.
- Es wurden weder individuelle Rohantworten
  noch personenbezogene Angaben in GitHub
  gespeichert.

### Konsequenzen und Prioritäten

1. **Priorität 1 – Einstieg für Smartphone-Nutzer:**
   Dateiauswahl, ZIP/Originalbezug, verständliche
   Fehlermeldung zu nicht passenden Medien,
   klare 3-Schritte-Kurzanleitung mit sauberem
   Unterschied zwischen manueller Demo und KI-Modus.
   Das ist als tatsächliche Hürde belegt.
2. **Priorität 2 – flexible Textgestaltung:**
   Titelpositionierung, Schriftgröße und
   Schriftarten; als konkreten Nutzerwunsch
   aufnehmen, zunächst kostengünstig und
   begrenzt priorisieren.
3. **Später untersuchen, nicht sofort umsetzen:**
   Musik (Lizenz-/Rechteprüfung), Voiceover
   (Medienworkflow, ggf. Kosten) und
   animierte Übergänge (Render-/UX-Aufwand).
4. **Weiter offen:** Test mit unabhängigen
   Unterkunftsbetrieben und echtem
   20–60-Sekunden-Material; erst dort
   Marktpotenzial und KI-Szenenauswahl messen.

**Sicherheit nach Testabschluss:** Streamlit-
Viewer-Freigabe und individuelles
`STAGING_PILOT_PASSWORD_1` wieder entfernen.
Ein bestätigter Widerruf liegt für diesen
neuen Testzugang **noch nicht** vor.


## Viewer-Zugriff nach erstem Test entzogen (27.12.2026)

Nach Abschluss des ersten iPhone-Bedienungstests wurde der Betreiber
aufgefordert, die eingeladene Testperson unter **Streamlit → Settings →
Sharing → Viewers** zu entfernen. Er bestätigte den Schritt mit
**„entfernt“**. Dies dokumentiert einen **vom Betreiber gemeldeten
Widerruf der Streamlit-Plattformfreigabe**; eine unabhängige
Zugriffskontrolle durch die Testperson liegt noch nicht vor.

**Noch ausstehend:** das neue individuelle Secret
`STAGING_PILOT_PASSWORD_1` in den Streamlit-Secrets entfernen,
die Test-App neu starten und eine zuvor angemeldete Pilotsitzung
neu laden, um die wirksame Sperre zu bestätigen. Das Entwicklersecret
`STAGING_ACCESS_PASSWORD` und `OPENAI_API_KEY` unverändert lassen.

Keine E-Mail-Adressen oder Passwörter in GitHub gespeichert.


## Pilot-Secret nach erstem Test entfernt (27.12.2026)

Nach dem nutzerbestätigten Entfernen der Streamlit-Viewer-Freigabe
für den ersten freiwilligen Tester wurde der Betreiber angewiesen,
ausschließlich die Zeile `STAGING_PILOT_PASSWORD_1`
in **Streamlit → Settings → Secrets** zu entfernen und
zu speichern. Er bestätigte den Schritt mit **„gespeichert“**.

**Status:** Entfernung des Pilot-Secrets **vom Betreiber gemeldet**.
Die Änderung ist erst nach erneuter Initialisierung der
Staging-App und Reload einer zuvor angemeldeten Sitzung
als wirksam bestätigt. Keine Secrets eingesehen, gespeichert
oder im Repository abgelegt. Das Entwicklerpasswort
`STAGING_ACCESS_PASSWORD` und der `OPENAI_API_KEY`
sollen unverändert bleiben.

**Nächster Schritt:** Streamlit-Reboot; anschließend prüfen,
ob eine bestehende Pilot-Sitzung nach Reload
die Passwortseite zeigt und nicht mehr in den
Testbereich gelangt. **Erst nach dieser Prüfung**
den Widerruf als technisch bestätigt werten.


## Streamlit-Reboot nach Pilot-Secret-Entfernung (27.12.2026)

Nach Entfernen der Viewer-Freigabe und dem vom Betreiber
bestätigten Speichern der Streamlit-Secrets ohne
`STAGING_PILOT_PASSWORD_1` wurde der Betreiber angewiesen,
die VeloCut-Staging-App neu zu starten. Er bestätigte den
Reboot mit **„neu gestartet“**.

**Status:** Reboot nach Secret-Entfernung vom Betreiber bestätigt.
Die tatsächliche Abweisung des alten Pilotpassworts wurde
**noch nicht** im Browser verifiziert. Bevor der Zugang als
endgültig widerrufen bewertet wird, muss in einer Streamlit-
autorisierten Browser-Sitzung die Anmeldung mit dem
früheren Pilotpasswort scheitern bzw. eine bestehende
Pilotsitzung nach Reload zur Passwortseite zurückkehren.
Das Entwicklerpasswort bleibt unverändert. Keine Secrets
im GitHub-Repository gespeichert.


## Abschließende Zugangssperre manuell bestätigt (27.12.2026)

Nach Entfernung der Streamlit-Viewer-Freigabe, Entfernung
des Pilottest-Secrets `STAGING_PILOT_PASSWORD_1`
und Reboot der Staging-App hat der Betreiber die
zwei Zugangstypen im Browser erneut geprüft.

Seine ausdrückliche Rückmeldung:
**„Entwicklerzugang funktioniert, altes pw nicht“**.
Damit ist der **Widerruf des bisherigen Pilotpassworts
durch Betreiberprüfung bestätigt**, während der
eigene Entwicklerzugang weiter zugänglich bleibt.
Dies ist kein unabhängiger Infrastruktur-Audit
und keine Bestätigung der Sperre aller bestehenden
Sessions auf allen Geräten. Die eingeladene
Testperson wurde bereits aus den Streamlit-Viewers
entfernt; der zweistufige Zugang ist damit
nach Betreiberangaben wirksam entzogen.
Es wurden keine Passwörter oder E-Mail-Adressen
im GitHub-Repository gespeichert.

Aus dem ersten realen Bedienungstest wird als
**erste Entwicklungskorrektur** die
Smartphone-Kurzanleitung in `staging_app.py`
umgesetzt (siehe `docs/PHASE32-MOBILE-QUICKSTART.md`).
