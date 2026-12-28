"""Separate, passwortgeschützte VeloCut-2.0-Testoberfläche.

NICHT die produktive app.py; kein Stripe-Login und keine öffentliche Paywall.
Die Anwendung muss separat bereitgestellt werden. Entwickler benötigen
STAGING_ACCESS_PASSWORD und OPENAI_API_KEY. Optionale Pilot-Zugänge
benötigen nur eigens konfigurierte separate Testpasswörter.
"""

from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

import streamlit as st

from prototype_intent import analyze_files
from user_goals import GoalParsingError
from ai_error_diagnostics import safe_goal_error_diagnosis
from preview_clips import PreviewError, pick_suggestions, render_report_previews
from manual_editor import (
    ClipEdit, EditorError, prepare_edited_segments,
    render_single_scene_preview, validate_manual_edits, validate_single_edit,
    validate_original_export_edits,
)
from scene_preview_state import (
    expire_scene_preview, read_current_scene_preview,
    scene_signature, store_scene_preview,
)
from timeline_frames import (
    TimelineError, render_storyboard, selected_slider_interval, timeline_bounds,
)
from video_probe import VideoProbeError, probe_video
from reel_export import (
    MAX_LOGO_BYTES, ReelExportError, ReelSegment, expected_reel_duration,
    normalize_brand_color, normalize_logo_png, render_test_reel,
)
from staging_preflight import VideoPreflightError, inspect_videos
from pilot_access import allowed_pilot_passwords, authorize_access, auth_fingerprint
from hotel_demo import validate_hotel_demo_video
from ai_trial_guard import AITrialLimitError, ProcessLocalTrialGate, validate_trial_inputs
from candidate_windows import generate_analysis_windows
from pilot_feedback import (
    PILOT_GROUPS, USABILITY_RESULTS, PAID_TRIAL_CHOICES, PRICE_BANDS,
    build_pilot_feedback,
)


LAB_BUILD = "Mehrvideo-KI 1 | 2026-12-28"


st.set_page_config(
    page_title="VeloCut 2.0 | KI-Labor",
    page_icon="🎬",
    layout="wide",
)


def _secret(key: str) -> str:
    """Keine Secrets, Fehlermeldungen oder Default-Keys ins UI ausgeben."""
    try:
        value = st.secrets.get(key, "")
    except (KeyError, FileNotFoundError):
        return ""
    return value if isinstance(value, str) else ""


def _bool_secret(key: str) -> bool:
    """Nur ein bewusst gesetztes boolesches true aus Secrets schaltet frei."""
    try:
        return st.secrets.get(key, False) is True
    except (KeyError, FileNotFoundError):
        return False


@st.cache_resource
def _get_ai_trial_gate() -> ProcessLocalTrialGate:
    # Prozesslokale Einmal-Sicherung, KEIN hartes/ausfallsicheres API-Budget.
    return ProcessLocalTrialGate()


st.title("🎬 VeloCut 2.0 – KI-Labor")
st.caption("Geschützter Entwicklungsbereich und begrenzte Pilotzugänge.")
st.caption(f"Testversion: {LAB_BUILD}")

access_password = _secret("STAGING_ACCESS_PASSWORD")
api_key = _secret("OPENAI_API_KEY")
pilot_passwords = allowed_pilot_passwords(
    access_password,
    tuple(_secret(f"STAGING_PILOT_PASSWORD_{n}") for n in range(1, 4)),
)

if len(access_password) < 16:
    st.error(
        "Testbereich gesperrt: Es fehlt ein starkes "
        "STAGING_ACCESS_PASSWORD (mindestens 16 Zeichen) in den App-Secrets."
    )
    st.stop()

# Ein Login ist nur solange gültig, wie der zugehörige Server-Secret
# unverändert besteht. So wird Passwortrotation unmittelbar wirksam.
access_role = st.session_state.get("velocut_access_role")
stored_fingerprint = st.session_state.get("velocut_access_fingerprint")
expected_fingerprint = auth_fingerprint(
    access_role, access_password, pilot_passwords,
)
if access_role is not None and (
    not expected_fingerprint or stored_fingerprint != expected_fingerprint
):
    # Entfernt auch alte Clips/Analysen vor einem Rollenwechsel oder
    # nach Passwortrotation. Keine Sessiondaten zwischen Rollen weitergeben.
    st.session_state.clear()
    access_role = None
elif access_role is None and "velocut_lab_authenticated" in st.session_state:
    # Alte Sitzungen aus der vorherigen Login-Implementierung übernehmen
    # keine gespeicherten Analysen oder Vorschauclips.
    st.session_state.clear()

if access_role is None:
    st.info("Nur für eingeladene Testpersonen oder Entwickler. Keine öffentliche Freigabe.")
    entered = st.text_input("Zugangspasswort", type="password")
    if st.button("Testbereich öffnen"):
        identified_role = authorize_access(entered, access_password, pilot_passwords)
        if identified_role is not None:
            st.session_state["velocut_access_role"] = identified_role
            st.session_state["velocut_access_fingerprint"] = auth_fingerprint(
                identified_role, access_password, pilot_passwords,
            )
            st.rerun()
        else:
            st.error("Zugang verweigert.")
    st.stop()

if st.sidebar.button("Abmelden"):
    st.session_state.clear()
    st.rerun()

is_pilot = access_role.startswith("pilot:")
if not is_pilot and not api_key:
    st.error("OPENAI_API_KEY ist für den Entwicklerzugang noch nicht konfiguriert.")
    st.stop()

if is_pilot:
    st.info(
        "Eingeladener Pilotmodus ohne KI-Kosten: Lade das zu deinem "
        "Originalvideo passende, bereits vorbereitete VeloCut-Analyseergebnis "
        "(.json) im Bereich 'Szenen-Vorschau ohne neue KI-Analyse' hoch. "
        "Du kannst Clips auswählen, das Reel exportieren und Feedback geben. "
        "Neue KI-Auswertungen sind in diesem Zugang gesperrt."
    )
    st.caption(
        "Nur eigene oder ausdrücklich freigegebene Aufnahmen verwenden. "
        "Bitte keine vertraulichen Personen-, Gäste- oder Kundendaten hochladen. "
        "Die Pilotversion ist kein öffentliches oder fertiges Produkt."
    )
else:
    st.info(
        "Entwicklungsversion: Es werden derzeit nur Einzelbilder, keine durchgehenden "
        "Bewegungen oder Tonspuren analysiert. Zeitfenster sind noch keine exakten Schnitte."
    )
    st.warning(
        "Nur Videos verwenden, deren Verarbeitung durch den externen KI-Anbieter "
        "erlaubt ist. Beim Start werden verkleinerte Bilder an die OpenAI-API gesendet. "
        "Jede Auswertung verursacht möglicherweise API-Kosten."
    )

# Kleiner, direkt sichtbarer Einstieg für die erste mobile Nutzung.
# Im Pilotmodus standardmäßig offen, für Entwickler nur optional.
# Die Anleitung nutzt keine API, keine zusätzlichen Bibliotheken und
# verändert weder Authentifizierung noch den bestehenden Exportablauf.
with st.expander(
    "📱 Erste Schritte am Handy – Hotel-Demo (ca. 10 Minuten)",
    expanded=is_pilot,
):
    st.markdown(
        "Die Hotel-Demo enthält **zwei manuell gewählte Ausschnitte**. "
        "Hier wird **keine KI-Szenenerkennung** getestet. "
        "Das Hochladen verarbeitet die Datei auf dem Testserver."
    )
    st.markdown(
        "**1. Dateien vorbereiten:** Das ZIP auf dem iPhone über "
        "**Teilen → In Dateien sichern** ablegen. Die Apple-App "
        "**Dateien** öffnen und das ZIP **einmal antippen**, "
        "damit ein Ordner mit MP4 und JSON entsteht. "
        "Auf Android das ZIP im Dateimanager entpacken."
    )
    st.markdown(
        "**2. Originalvideo und JSON hochladen:** Oben die **MP4** "
        "aus **Dateien / Durchsuchen** wählen – **nicht aus Fotos** "
        "und nicht ein separat über WhatsApp gesendetes Video. "
        "Danach unten im Abschnitt **Szenen-Vorschau ohne neue KI-Analyse** "
        "die **JSON-Datei aus demselben entpackten Ordner** wählen, "
        "die passende Video-Zuordnung bestätigen und "
        "**Vorschau aus gespeichertem Ergebnis erstellen** antippen."
    )
    st.markdown(
        "**3. Reel erstellen:** Die zwei Vorschauen prüfen, "
        "beide Szenen auswählen und bei **Test-Reel als MP4 erstellen** "
        "Hochformat **9:16**, auf Wunsch **1080 × 1920**, "
        "**Direkt aus Originalvideo** und **Ohne Ton** wählen. "
        "Optional Titel und Schlusszeile einschalten. "
        "Fertiges Reel herunterladen."
    )
    st.markdown(
        "**4. Feedback (freiwillig):** Den Bereich "
        "**Freiwilliger Markttest** nach dem Export öffnen und "
        "die Antworten bei Bedarf als JSON herunterladen."
    )
    st.caption(
        "Wenn Video und Demo-JSON nicht zusammenpassen, "
        "die bisherige Videodatei oben entfernen und **exakt die MP4 "
        "aus dem entpackten ZIP-Ordner** erneut auswählen. "
        "Das Video nicht vorher in der Foto-App speichern oder "
        "per WhatsApp als Video weiterleiten. "
        "Für diese Demo fallen keine OpenAI-API-Kosten an."
    )


# Geschuetzter Entwicklertest: ohne bewusstes Secret keine bezahlte Analyse.
# Die Projekt-/Key-Ausgabengrenze muss EXTERN auf der API-Plattform
# durchgesetzt sein. Diese Checkbox allein hat KEINE Budgetwirkung.
ai_smoke_unlocked = False
ai_spend_limit_confirmed = False
if not is_pilot:
    ai_smoke_unlocked = _bool_secret("STAGING_AI_SMOKE_TEST_ENABLED")
    st.caption(
        "Entwickler-KI-Test: 1 bis 3 Videos, je maximal 60 Sekunden "
        "und 30 MB (zusammen 75 MB). Maximal 24 grobe Analysefenster "
        "ueber alle Videos; keine zusaetzliche Detailanalyse. "
        "Nur ein Startversuch pro laufendem Serverprozess, "
        "ein Neustart setzt ihn zurueck. API-Kosten sind moeglich."
    )
    if not ai_smoke_unlocked:
        st.warning(
            "Kostenpflichtige KI-Analyse derzeit deaktiviert. "
            "Zuerst einen separaten OpenAI-API-Key mit erzwungenem "
            "Ausgabenlimit einrichten. Danach kann der Betreiber "
            "STAGING_AI_SMOKE_TEST_ENABLED = true in den "
            "Streamlit-Secrets setzen. Bitte keinen Schluessel hier eingeben."
        )
    else:
        ai_spend_limit_confirmed = st.checkbox(
            "Ich bestaetige: Der aktive API-Key hat ein erzwungenes "
            "Ausgabenlimit, und ich moechte genau einen kostenpflichtigen "
            "KI-Test starten.",
            value=False,
            key="velocut_ai_test_spend_confirmed",
        )

uploads = st.file_uploader(
    "1 bis 3 Testvideos hochladen (je maximal 60 Sekunden)",
    type=["mp4", "mov", "m4v", "avi"],
    accept_multiple_files=True,
)
# Diese Formularfelder gehören nur zur (potenziell kostenpflichtigen)
# KI-Analyse des Entwicklerzugangs, niemals zur Pilotoberfläche.
options = {
    "Automatisch bestimmen": None,
    "Motorrad / Action": "motorcycle_action",
    "Fitness": "fitness",
    "Reise / Outdoor": "travel_outdoor",
    "Allgemein": "general",
}
instruction = ""
category_label = "Automatisch bestimmen"
refine = False
preview_after_analysis = False
if not is_pilot:
    instruction = st.text_area(
        "Was soll das Reel zeigen?",
        value="Zeige die spannendsten Momente",
        help="Beispiele: Zeig Hotelzimmer, Pool und Garten; Zeig Bergpanoramen",
    )
    category_label = st.selectbox(
        "Erkannte Kategorie bei Bedarf überschreiben", list(options)
    )
    refine = st.checkbox("Interessante Stellen genauer untersuchen", value=False, help="Fuer den einmaligen KI-Smoketest ausgeschaltet lassen; mehr API-Aufrufe moeglich.")
    preview_after_analysis = st.checkbox(
        "Abspielbare Vorschau nach der Analyse erstellen",
        value=True,
        help="Kurze MP4-Vorschauen werden lokal erstellt. Dafür fallen keine "
             "zusätzlichen KI-API-Aufrufe an.",
    )


def _write_uploaded_videos(uploaded, directory: str) -> list[Path]:
    if not uploaded or len(uploaded) > 3:
        raise ValueError("Bitte 1 bis 3 Originalvideos hochladen.")
    if (
        any(item.size > 80 * 1024 * 1024 for item in uploaded)
        or sum(item.size for item in uploaded) > 160 * 1024 * 1024
    ):
        raise ValueError("Maximal 80 MB pro Video und 160 MB insgesamt.")
    result = []
    for index, item in enumerate(uploaded, 1):
        suffix = Path(item.name).suffix.lower()
        if suffix not in {".mp4", ".mov", ".m4v", ".avi"}:
            raise ValueError("Nicht erlaubtes Upload-Format.")
        path = Path(directory) / f"video_{index}{suffix}"
        path.write_bytes(item.getbuffer())
        result.append(path)
    return result


if st.button("🔍 Video prüfen (ohne KI-Kosten)"):
    if not uploads:
        st.error("Bitte zuerst das neue Testvideo hochladen.")
    else:
        try:
            with tempfile.TemporaryDirectory(prefix="velocut_preflight_") as directory:
                video_paths = _write_uploaded_videos(uploads, directory)
                infos = inspect_videos(video_paths)
            st.success("Technische Prüfung bestanden. Noch keine KI-Analyse gestartet.")
            for info in infos:
                st.caption(
                    f"{info.source_id}: {info.duration_seconds:.1f} Sekunden, "
                    f"{info.width} × {info.height} Pixel"
                )
            planned_windows = sum(
                len(generate_analysis_windows(
                    info.source_id, info.duration_seconds,
                    video_count=len(infos),
                ))
                for info in infos
            )
            st.caption(
                f"Geplante grobe KI-Bildanalysen: {planned_windows} "
                "Zeitfenster insgesamt (plus ein Aufruf fuer den Textwunsch). "
                "Die gesamte Videolaenge wird abgedeckt, "
                "aber kurze Ereignisse zwischen Stichproben koennen fehlen."
            )
        except VideoPreflightError as exc:
            st.error(str(exc))
        except Exception as exc:
            st.error(
                "Technische Video-Prüfung fehlgeschlagen "
                f"({type(exc).__name__}). Es wurde keine KI-Analyse gestartet."
            )


def _uploads_still_match_preview(uploaded) -> bool:
    """Eine lokal gerenderte Vorschau darf nicht aus fremden Uploads stammen."""
    expected = st.session_state.get("velocut_preview_source_hashes")
    return bool(
        uploaded and expected
        and tuple(
            hashlib.sha256(item.getbuffer()).hexdigest()
            for item in uploaded
        ) == tuple(expected)
    )


def _scene_cut_changed(preview_key: str) -> None:
    """Slider- oder Zahlenfeld-Änderung räumt alte Einzelvorschau sofort ab."""
    expire_scene_preview(st.session_state, preview_key)


def _remember_previews(
    clips, report_bytes: bytes, uploaded, *, manual_demo: bool = False,
) -> None:
    """Nur komprimierte Clips und Upload-Hashwerte, niemals Originaldateien sichern."""
    source_hashes = tuple(
        hashlib.sha256(item.getbuffer()).hexdigest() for item in uploaded
    )
    identifier = hashlib.sha256(
        report_bytes + ("|".join(source_hashes)).encode("ascii")
    ).hexdigest()[:16]
    st.session_state["velocut_preview_id"] = identifier
    st.session_state["velocut_preview_manual_demo"] = manual_demo
    st.session_state["velocut_preview_source_hashes"] = source_hashes
    # Alte Filmstreifen zu anderen Uploads nicht unnötig im Speicher halten.
    for key in list(st.session_state):
        if (
            key.startswith("velocut_storyboard_")
            or key.startswith("velocut_timeline_slider_")
            or key.startswith("velocut_scene_cut_preview_")
        ):
            st.session_state.pop(key, None)
    # Ein alter Export darf nach neuen Vorschaudaten nicht abrufbar bleiben.
    st.session_state.pop("velocut_reel_bytes", None)
    st.session_state.pop("velocut_reel_signature", None)
    st.session_state["velocut_preview_clips"] = [
        {
            "source_id": clip.source_id,
            "start_seconds": clip.start_seconds,
            "end_seconds": clip.end_seconds,
            "score": clip.score,
            "summary": clip.summary,
            "mp4_bytes": clip.mp4_bytes,
            "similar_view_as": clip.similar_view_as,
        }
        for clip in clips
    ]


def _display(report: dict, *, show_refined: bool, download_key: str) -> None:
    st.subheader("Ergebnis dieser Analyse")
    st.caption(
        "Erkannt: " + (", ".join(report.get("detected_categories", [])) or "Unklar")
    )
    # Sichtbar machen, wie der freie Nutzerwunsch verstanden wurde.
    goal = report.get("goal") or {}
    tag_names = {
        "motorcycle": "Motorräder", "cornering": "Kurven",
        "scenery": "Landschaften", "mountains": "Berge",
        "sunset": "Sonnenuntergang", "fitness": "Fitness",
        "exercise": "Übungen", "vehicles": "Fahrzeuge",
        "wheelie": "Wheelie", "interior": "Innenräume",
        "bedroom": "Schlafzimmer", "bed": "Betten",
        "window": "Fenster", "pool": "Pool", "garden": "Garten",
        "terrace": "Terrasse", "building": "Gebaeude",
        "kitchen": "Kueche", "bathroom": "Badezimmer",
    }
    focus = goal.get("focus_tags") or []
    if focus:
        st.markdown(
            "**Verstandenes Ziel:** " +
            ", ".join(tag_names.get(tag, tag) for tag in focus)
        )
    elif goal.get("uncheckable_requests"):
        st.caption("Keine sicher aus Bildern prüfbare Zielvorgabe abgeleitet.")
    less_important = goal.get("deemphasized_tags") or []
    excluded = goal.get("excluded_tags") or []
    if less_important:
        st.caption(
            "Nur Nebenmotiv (nicht verboten): " +
            ", ".join(tag_names.get(tag, tag) for tag in less_important)
        )
    if excluded:
        st.caption(
            "Ausgeschlossen: " +
            ", ".join(tag_names.get(tag, tag) for tag in excluded)
        )
    result = report.get("refinement") if show_refined and "refinement" in report else None
    if result:
        st.caption(f"Detailprüfung: {result['inspected_windows']} weitere Zeitfenster")
        if result.get("cut_crossing_windows_ignored"):
            st.caption(
                f"Schnittprüfung: {result['cut_crossing_windows_ignored']} "
                "Zeitfenster mit Bildwechsel ausgelassen."
            )
        if result.get("notice"):
            st.info(result["notice"])
        rows = result.get("suggestions", [])
    else:
        if report.get("notice"):
            st.info(str(report["notice"]))
        rows = report.get("recommendations", [])

    if not rows:
        st.warning(
            "Keine passend nachgewiesenen Szenen. Bitte einen anderen Wunsch "
            "ausprobieren oder eine genauere Analyse durchführen."
        )
    else:
        for index, item in enumerate(rows, 1):
            st.markdown(
                f"**{index}. {item['summary']}** · "
                f"{item['source_id']} · "
                f"{item['start_seconds']:.2f}–{item['end_seconds']:.2f}s · "
                f"Bewertung {item['score']:.1f}/100"
            )
            st.caption(item["reason"])
    st.download_button(
        "JSON-Ergebnis herunterladen",
        data=json.dumps(report, indent=2, ensure_ascii=False).encode("utf-8"),
        file_name="velocut_analysis.json",
        mime="application/json",
        key=f"download_{download_key}",
    )


if not is_pilot and st.button("🤖 Inhalt und Wunsch analysieren", type="primary"):
    if not ai_smoke_unlocked:
        st.error("Der kostenpflichtige KI-Test ist serverseitig gesperrt.")
    elif not ai_spend_limit_confirmed:
        st.error("Bitte erst den erzwungenen API-Key-Ausgabenschutz bestaetigen.")
    elif not uploads or not 1 <= len(uploads) <= 3:
        st.error("Fuer diesen KI-Test bitte 1 bis 3 Videos hochladen.")
    elif refine:
        st.error("Fuer den KI-Kostentest bitte die zusaetzliche Detailanalyse deaktivieren.")
    elif len(instruction) > 1000:
        st.error("Nutzerwunsch ist zu lang (max. 1000 Zeichen).")
    elif any(item.size > 80 * 1024 * 1024 for item in uploads) or sum(item.size for item in uploads) > 160 * 1024 * 1024:
        st.error("Maximal 80 MB pro Video und 160 MB insgesamt für die Testinstanz.")
    else:
        state = {"stage": "Video lokal prüfen", "api_started": False}

        def record_stage(label: str) -> None:
            state["stage"] = label

        with st.spinner("Video wird geprüft und danach nur bei gültigen Daten analysiert ..."):
            try:
                from openai import OpenAI

                preview_warning = None
                with tempfile.TemporaryDirectory(prefix="velocut_staging_") as directory:
                    paths = _write_uploaded_videos(uploads, directory)

                    # Die technischen Grenzen müssen VOR den OpenAI-Aufrufen
                    # überprüft werden, damit keine vermeidbaren Kosten entstehen.
                    infos = inspect_videos(paths)
                    validate_trial_inputs(
                        video_sizes=[item.size for item in uploads],
                        video_durations_seconds=[x.duration_seconds for x in infos],
                        instruction=instruction,
                        refine=refine,
                    )
                    st.caption(
                        "Technisch geprüft: " +
                        ", ".join(
                            f"{item.source_id}: {item.duration_seconds:.1f}s"
                            for item in infos
                        )
                    )

                    # Einmalig je laufendem Prozess (Neustart setzt zurueck).
                    # Vor dem Aufruf reservieren, auch wenn API danach scheitert.
                    if not _get_ai_trial_gate().reserve():
                        raise AITrialLimitError(
                            "Der einmalige KI-Test wurde auf dieser "
                            "Serverinstanz bereits gestartet. Bitte keine "
                            "erneute Analyse ausloesen; den gespeicherten "
                            "JSON-Bericht verwenden."
                        )
                    state["api_started"] = True
                    report = analyze_files(
                        OpenAI(api_key=api_key, timeout=60.0, max_retries=0),
                        paths,
                        instruction=instruction,
                        category_override=options[category_label],
                        refine=False,
                        progress=record_stage,
                    )
                    # Den bereits kostenpflichtig erstellten Report unbedingt
                    # vor einem möglichen lokalen Vorschaufehler sichern.
                    history = st.session_state.get("velocut_lab_history", [])
                    history.append({
                        "build": LAB_BUILD,
                        "instruction": instruction,
                        "category": category_label,
                        "refined": refine,
                        "report": report,
                    })
                    st.session_state["velocut_lab_history"] = history[-4:]
                    st.success("Analyse abgeschlossen; Ergebnis ist gespeichert.")

                    if preview_after_analysis:
                        state["stage"] = "Lokale Video-Vorschau"
                        try:
                            clips = render_report_previews(paths, report)
                            expected_preview_count = min(len(pick_suggestions(report)), 3)
                            dropped = expected_preview_count - len(clips)
                            if dropped:
                                st.warning(
                                    f"{dropped} Vorschlag/Vorschläge wegen erkannter "
                                    "harter Bildwechsel mitten im Clip ausgelassen. "
                                    "Die vorhandenen KI-Szenenbeschreibungen werden "
                                    "nicht eigenmächtig auf andere Zeiträume übertragen."
                                )
                            report_bytes = json.dumps(
                                report, sort_keys=True, ensure_ascii=False
                            ).encode("utf-8")
                            _remember_previews(clips, report_bytes, uploads)
                        except Exception as exc:
                            # Fehler beim kostenfreien lokalen Rendering
                            # dürfen niemals die Analyseergebnisse verstecken.
                            preview_warning = (
                                "Die KI-Analyse wurde gespeichert, aber "
                                "die lokale Video-Vorschau konnte nicht "
                                f"erstellt werden ({type(exc).__name__})."
                            )
                    else:
                        st.session_state.pop("velocut_preview_clips", None)
                        st.session_state.pop("velocut_preview_id", None)
                        st.session_state.pop("velocut_preview_source_hashes", None)
                        st.session_state.pop("velocut_reel_bytes", None)
                        st.session_state.pop("velocut_reel_signature", None)

                if preview_warning:
                    st.warning(preview_warning)
            except VideoPreflightError as exc:
                st.error("Video-Prüfung: " + str(exc))
                st.info("Es wurden keine OpenAI-Anfragen gestartet.")
            except AITrialLimitError as exc:
                st.error(str(exc))
                if not state["api_started"]:
                    st.info("Dieser Versuch hat keine neuen OpenAI-Anfragen gestartet.")
            except GoalParsingError as exc:
                # Niemals den rohen Providerfehler ausgeben: enthaelt
                # potenziell Konto-IDs, Prompts oder andere private Daten.
                st.error(
                    "KI-Fehler im Schritt Nutzerwunsch verstehen: "
                    + safe_goal_error_diagnosis(exc)
                )
                st.caption(
                    "Es werden ausschliesslich technische Statuscodes "
                    "oder lokale Fehlerkategorien gezeigt, keine "
                    "API-Schluessel oder Anfrageinhalte."
                )
                if state["api_started"]:
                    st.warning(
                        "Der einmalige Analyseversuch ist bereits belegt. "
                        "Bitte nicht erneut analysieren oder zum Zuruecksetzen "
                        "der Sperre neu starten; zuerst den Fehler auswerten."
                    )
            except ValueError as exc:
                reason = str(exc)
                # Nur bekannte, selbst formulierte Limits sicher anzeigen.
                known = (
                    "Prototyp-Limit:",
                    "Zu viele Zeitfenster:",
                    "Video benötigt bis zu ",
                    "Video benötigt",
                    "Nutzeranweisung ist zu lang",
                )
                safe_reason = (
                    reason if reason.startswith(known)
                    else "Bitte die technische Video-Prüfung und den Analyseabschnitt kontrollieren."
                )
                st.error(
                    f"Fehler im Schritt „{state['stage']}“ (ValueError). "
                    f"{safe_reason}"
                )
                if state["api_started"]:
                    st.warning(
                        "Möglicherweise wurden bereits API-Anfragen berechnet. "
                        "Bitte vorerst keine neue Analyse starten."
                    )
            except Exception as exc:
                st.error(
                    f"Fehler im Schritt „{state['stage']}“ "
                    f"({type(exc).__name__}). "
                    "Bitte die Fehlermeldung oder die geschützten Serverlogs prüfen."
                )
                if state["api_started"]:
                    st.warning(
                        "Möglicherweise wurden bereits API-Anfragen berechnet. "
                        "Bitte vorerst keine neue Analyse starten."
                    )

history = st.session_state.get("velocut_lab_history", [])
if history:
    st.divider()
    st.subheader("Analysen vergleichen")
    st.caption(
        "Die letzten bis zu vier Auswertungen bleiben nur innerhalb dieser "
        "Streamlit-Sitzung zum Vergleich sichtbar."
    )
    for index, entry in enumerate(reversed(history)):
        caption = f"{entry['instruction'] or '(ohne Vorgabe)'} · {entry['category']}"
        with st.expander(caption, expanded=(index == 0)):
            if entry.get("build") != LAB_BUILD:
                st.warning(
                    "Dies ist ein gespeichertes Ergebnis einer früheren "
                    "Testversion. Bitte die Analyse neu starten, um die "
                    "korrigierte Wunsch-Erkennung zu prüfen."
                )
            _display(
                entry["report"], show_refined=entry["refined"],
                download_key=str(index),
            )


st.divider()
st.subheader("🎞️ Szenen-Vorschau ohne neue KI-Analyse")
st.caption(
    "Du hast schon eine Analyse- oder Demo-JSON? Lade das passende Originalvideo oben "
    "hoch und wähle hier die zugehörige JSON-Datei. "
    "Die Vorschau verwendet ausschließlich FFmpeg, keine OpenAI-API."
)
saved_report = st.file_uploader(
    "Vorhandenes Analyse- oder Demoergebnis hochladen (.json oder .txt)",
    type=["json", "txt"],
    key="velocut_import_report",
)
same_video_confirmed = st.checkbox(
    "Die hochgeladenen Originalvideos passen zu den Zeitfenstern im JSON "
    "(bei mehreren Dateien in derselben Reihenfolge).",
    key="velocut_same_video_confirmed",
)

if st.button("🎞️ Vorschau aus gespeichertem Ergebnis erstellen", type="secondary"):
    if not uploads:
        st.error("Bitte zuerst das zugehörige Originalvideo oben hochladen.")
    elif saved_report is None:
        st.error("Bitte das gespeicherte JSON-Analyseergebnis auswählen.")
    elif not same_video_confirmed:
        st.error("Bitte bestätigen, dass die Originalvideos zur Analyse gehören.")
    elif saved_report.size > 1024 * 1024:
        st.error("Die JSON-Datei darf maximal 1 MB groß sein.")
    else:
        with st.spinner("Aus den bereits erkannten Zeiten werden kurze MP4-Clips erstellt ..."):
            try:
                report_bytes = saved_report.getvalue()
                report = json.loads(report_bytes.decode("utf-8-sig"))
                if not isinstance(report, dict) or not report.get("mode"):
                    raise PreviewError("Dies ist kein VeloCut-Analyse- oder Demobericht.")
                validate_hotel_demo_video(report, uploads)
                with tempfile.TemporaryDirectory(prefix="velocut_preview_") as directory:
                    paths = _write_uploaded_videos(uploads, directory)
                    clips = render_report_previews(paths, report)
                skipped = min(len(pick_suggestions(report)), 3) - len(clips)
                if skipped:
                    st.warning(
                        f"{skipped} Vorschlag/Vorschläge wegen erkannter "
                        "harter Bildwechsel mitten im Clip ausgelassen. "
                        "Dafür wird keine neue KI-Analyse benötigt."
                    )
                _remember_previews(
                    clips, report_bytes, uploads,
                    manual_demo=(report.get("mode") == "manual_demo_time_windows_no_ai"),
                )
                if clips:
                    st.success(
                        f"{len(clips)} Vorschauclip(s) erstellt. "
                        "Du kannst sie jetzt direkt ansehen und bewerten."
                    )
                else:
                    st.warning("Die JSON-Analyse enthält keine ausgewählten Highlights.")
            except (ValueError, PreviewError, UnicodeError, json.JSONDecodeError) as exc:
                st.error(
                    f"Vorschau nicht möglich: {exc}"
                )
                if (
                    isinstance(exc, PreviewError)
                    and "Video und Demo-JSON passen nicht zusammen" in str(exc)
                ):
                    st.info(
                        "📱 Handy-Tipp: Oben die bisherige MP4 entfernen. "
                        "Das Test-ZIP in der Dateien-App entpacken und "
                        "die Original-MP4 über „Dateien / Durchsuchen“ "
                        "aus dem entpackten Ordner neu hochladen – "
                        "nicht über die Fotomediathek oder als WhatsApp-Video. "
                        "Die JSON-Datei muss aus demselben Paket stammen."
                    )
            except Exception as exc:
                st.error(
                    "Die Vorschau konnte nicht erstellt werden "
                    f"({type(exc).__name__}). Bitte Streamlit-Protokolle prüfen."
                )

clips_to_show = st.session_state.get("velocut_preview_clips", [])
preview_identifier = st.session_state.get("velocut_preview_id", "")
if clips_to_show:
    manual_demo = st.session_state.get("velocut_preview_manual_demo", False)
    st.subheader(
        "Deine manuell vorbereiteten Demo-Ausschnitte" if manual_demo
        else "Deine abspielbaren Highlight-Vorschläge"
    )
    if manual_demo:
        st.info(
            "Diese zwei Demo-Szenen wurden manuell für die Bedienprüfung "
            "festgelegt – nicht von der KI erkannt oder bewertet. "
            "Bitte daraus keine Aussagen über die KI-Szenenauswahl ableiten."
        )
    st.caption(
        "Die Vorschau zeigt genau die ausgewählten Zeitfenster, noch "
        "keine finalen Schnitte. Bewertungen bleiben in dieser Sitzung."
    )
    grades = []
    selected_for_reel = []
    edited_ranges = {}
    for index, clip in enumerate(clips_to_show, 1):
        st.markdown(
            f"**Szene {index}: {clip['summary']}**  "
            f"({clip['source_id']}, "
            f"{clip['start_seconds']:.2f}–{clip['end_seconds']:.2f}s)"
        )
        st.caption(
            f"{'Manuelle Demo-Vorschau' if manual_demo else 'Original-KI-Vorschau'} "
            f"· Szene {index} · "
            f"{clip['end_seconds'] - clip['start_seconds']:.2f} Sekunden "
            "(bleibt unverändert)"
        )
        st.video(clip["mp4_bytes"], format="video/mp4")
        if clip.get("similar_view_as") is not None:
            st.info(
                f"Vermutlich dieselbe Kameraperspektive wie Szene "
                f"{clip['similar_view_as']}. Für ein Landschafts-Reel "
                "könnte diese Ansicht eine Wiederholung sein. "
                "Bei Action kann es trotzdem ein eigener guter Moment sein."
            )
        grade = st.radio(
            f"Wie gut passt Szene {index} zu deinem Wunsch?",
            ["Noch nicht bewertet", "Gut", "Nicht gut"],
            horizontal=True,
            key=f"velocut_grade_{preview_identifier}_{index}",
        )
        include_in_reel = st.checkbox(
            f"Szene {index} ins Test-Reel aufnehmen",
            value=True,
            key=f"velocut_reel_clip_{preview_identifier}_{index}",
        )
        if include_in_reel:
            selected_for_reel.append((index, clip))
        with st.expander(f"✂️ Szene {index} – Zeitleiste und Schnittpunkte"):
            scene_preview_key = (
                f"velocut_scene_cut_preview_{preview_identifier}_{index}"
            )
            st.caption(
                f"{'Demo-Zeitfenster' if manual_demo else 'KI-Vorschlag'}: "
                f"{clip['start_seconds']:.2f}–"
                f"{clip['end_seconds']:.2f} Sekunden. "
                "Wähle Start und Ende per Schieberegler (0,01 s Schritte). "
                "Vorschaubilder zeigen den Bereich um die vorgeschlagene Szene. "
                f"Die Vorschau oben zeigt den ursprünglichen "
                f"{'Demo-' if manual_demo else 'KI-'}Ausschnitt. "
                "Darunter kannst du deinen veränderten Ausschnitt einzeln "
                "abspielen, bevor du das Reel exportierst."
            )
            storyboard_key = f"velocut_storyboard_{preview_identifier}_{index}"
            board = st.session_state.get(storyboard_key)
            if board is None and st.button(
                f"🎞️ Vorschaubilder für Szene {index} laden (ohne KI)",
                key=f"velocut_load_storyboard_{preview_identifier}_{index}",
            ):
                old_hashes = st.session_state.get("velocut_preview_source_hashes")
                matching_uploads = (
                    uploads and old_hashes
                    and tuple(
                        hashlib.sha256(item.getbuffer()).hexdigest()
                        for item in uploads
                    ) == tuple(old_hashes)
                )
                if not matching_uploads:
                    st.error(
                        "Bitte dieselben Originalvideos wie bei dieser Vorschau "
                        "hochladen und die Vorschau gegebenenfalls neu erstellen."
                    )
                else:
                    try:
                        with st.spinner(
                            "Sieben kleine Filmframes werden lokal erzeugt ..."
                        ):
                            with tempfile.TemporaryDirectory(
                                prefix="velocut_storyboard_"
                            ) as directory:
                                originals = _write_uploaded_videos(
                                    uploads, directory
                                )
                                source_number = int(
                                    clip["source_id"].removeprefix("video-")
                                )
                                if not 1 <= source_number <= len(originals):
                                    raise TimelineError(
                                        "Quellvideo ist nicht vorhanden."
                                    )
                                source_path = originals[source_number - 1]
                                metadata = probe_video(
                                    source_path, source_id=clip["source_id"]
                                )
                                low, high = timeline_bounds(
                                    clip["start_seconds"], clip["end_seconds"],
                                    metadata.duration_seconds,
                                )
                                image_bytes = render_storyboard(
                                    source_path, low=low, high=high,
                                    duration_seconds=metadata.duration_seconds,
                                )
                        board = {
                            "low": low, "high": high, "jpeg": image_bytes,
                        }
                        st.session_state[storyboard_key] = board
                    except (TimelineError, VideoProbeError, ValueError) as exc:
                        st.warning(f"Zeitleiste nicht verfügbar: {exc}")
                    except Exception as exc:
                        st.warning(
                            "Zeitleiste konnte nicht erstellt werden "
                            f"({type(exc).__name__}). "
                            "Die genaue Sekundeneingabe bleibt möglich."
                        )
            if board is not None:
                st.image(
                    board["jpeg"],
                    caption=(
                        "Filmstreifen aus dem Originalvideo. "
                        "Die Zeitangaben gelten im Originalvideo."
                    ),
                    use_container_width=True,
                )
                initial = (
                    max(board["low"], min(
                        board["high"], round(clip["start_seconds"], 2)
                    )),
                    max(board["low"], min(
                        board["high"], round(clip["end_seconds"], 2)
                    )),
                )
                chosen = st.slider(
                    f"Szene {index}: Anfang und Ende verschieben",
                    min_value=float(board["low"]),
                    max_value=float(board["high"]),
                    value=initial,
                    step=0.01,
                    format="%.2f s",
                    key=f"velocut_timeline_slider_{preview_identifier}_{index}",
                    on_change=_scene_cut_changed,
                    args=(scene_preview_key,),
                    help=(
                        "Ziehe die beiden Griffe unter den Bildern. "
                        "Maximal 10 Sekunden Länge. Harte Bildwechsel "
                        "werden beim Export noch einmal geprüft."
                    ),
                )
                edited_start, edited_end = selected_slider_interval(
                    chosen,
                    (clip["start_seconds"], clip["end_seconds"]),
                )
                st.caption(
                    f"Gewählter Ausschnitt: {edited_start:.2f}–"
                    f"{edited_end:.2f}s "
                    f"({edited_end - edited_start:.2f}s)."
                )
            else:
                st.caption(
                    "Für die Bild-Zeitleiste oben auf „Vorschaubilder laden“ "
                    "klicken. Bis dahin sind die bisherigen Sekundenfelder verfügbar."
                )
                start_col, end_col = st.columns(2)
                edited_start = start_col.number_input(
                    f"Szene {index}: Start (Sekunden)",
                    min_value=0.0, max_value=60.05, step=0.25,
                    value=float(clip["start_seconds"]),
                    format="%.3f",
                    key=f"velocut_edit_start_{preview_identifier}_{index}",
                    on_change=_scene_cut_changed,
                    args=(scene_preview_key,),
                )
                edited_end = end_col.number_input(
                    f"Szene {index}: Ende (Sekunden)",
                    min_value=0.0, max_value=60.05, step=0.25,
                    value=float(clip["end_seconds"]),
                    format="%.3f",
                    key=f"velocut_edit_end_{preview_identifier}_{index}",
                    on_change=_scene_cut_changed,
                    args=(scene_preview_key,),
                )
            edited_ranges[index] = (edited_start, edited_end)
            scene_edit = ClipEdit(
                source_id=clip["source_id"],
                start_seconds=edited_start,
                end_seconds=edited_end,
                suggested_start=clip["start_seconds"],
                suggested_end=clip["end_seconds"],
                mp4_bytes=clip["mp4_bytes"],
            )
            scene_preview_signature = scene_signature(
                preview_identifier, index, clip["source_id"],
                edited_start, edited_end,
            )
            saved_scene_preview = read_current_scene_preview(
                st.session_state, scene_preview_key,
                scene_preview_signature,
                uploads_match=_uploads_still_match_preview(uploads),
            )
            if st.session_state.get(f"{scene_preview_key}_outdated"):
                st.warning(
                    "Die vorherige bearbeitete Schnittvorschau ist nicht "
                    "mehr aktuell und wurde entfernt. Der Videoplayer "
                    "OBERHALB dieses ✂️-Editors zeigt weiterhin den "
                    f"ursprünglichen {'Demo-' if manual_demo else 'KI-'}Ausschnitt. "
                    "Klicke unten auf "
                    "„Bearbeitete Szene als Vorschau erstellen“, um "
                    "den neuen Ausschnitt zu sehen."
                )

            scene_preview_error = None
            try:
                validate_single_edit(scene_edit)
            except EditorError as exc:
                scene_preview_error = str(exc)
                st.warning(f"Einzelvorschau noch nicht möglich: {exc}")
            st.caption(
                "Die Schnittvorschau verwendet nur FFmpeg, ohne KI-Kosten. "
                "Sie zeigt den gewählten Ausschnitt mit vorhandenem "
                "Originalton. Der endgültige Reel-Ton wird weiter unten gewählt."
            )
            if st.button(
                f"▶️ Bearbeitete Szene {index} als Vorschau erstellen",
                key=f"velocut_make_scene_preview_{preview_identifier}_{index}",
                disabled=scene_preview_error is not None,
            ):
                try:
                    if not _uploads_still_match_preview(uploads):
                        raise EditorError(
                            "Bitte dieselben Originalvideos wie bei der "
                            "Vorschauerstellung hochladen. Die Dateien "
                            "wurden entfernt oder ausgetauscht."
                        )
                    with st.spinner(
                        "Der einzelne Ausschnitt wird lokal gerendert ..."
                    ):
                        if scene_edit.changed:
                            with tempfile.TemporaryDirectory(
                                prefix="velocut_single_scene_"
                            ) as directory:
                                originals = _write_uploaded_videos(
                                    uploads, directory
                                )
                                source_id = scene_edit.source_id
                                if not source_id.startswith("video-"):
                                    raise EditorError(
                                        "Ungültige Originalvideo-Quelle."
                                    )
                                try:
                                    source_number = int(source_id[6:])
                                except ValueError as exc:
                                    raise EditorError(
                                        "Ungültige Originalvideo-Quelle."
                                    ) from exc
                                if not 1 <= source_number <= len(originals):
                                    raise EditorError(
                                        "Originalvideo nicht verfügbar."
                                    )
                                single_bytes = render_single_scene_preview(
                                    scene_edit, originals[source_number - 1]
                                )
                        else:
                            single_bytes = render_single_scene_preview(scene_edit)
                    store_scene_preview(
                        st.session_state, scene_preview_key,
                        scene_preview_signature, single_bytes,
                    )
                    saved_scene_preview = st.session_state[scene_preview_key]
                    st.success(
                        "Bearbeitete Szene bereit. "
                        "Sieh dir unten den tatsächlichen Schnitt an."
                    )
                except EditorError as exc:
                    st.error(f"Schnittvorschau nicht möglich: {exc}")
                except Exception as exc:
                    st.error(
                        "Einzelvorschau fehlgeschlagen "
                        f"({type(exc).__name__}). "
                        "Bitte geschützte Serverlogs prüfen."
                    )
            if saved_scene_preview is not None:
                st.markdown(
                    f"**✅ Aktuelle BEARBEITETE Schnittvorschau "
                    f"für Szene {index} · "
                    f"{edited_end - edited_start:.2f} Sekunden**"
                )
                st.video(
                    saved_scene_preview["mp4_bytes"],
                    format="video/mp4",
                )
                st.caption(
                    f"Das ist der bearbeitete Ausschnitt "
                    f"({edited_end - edited_start:.2f} Sekunden). "
                    "Er wird nicht automatisch in das Reel übernommen; "
                    "deine aktuellen Schnittwerte gelten beim Reel-Export."
                )
        grades.append({
            "source_id": clip["source_id"],
            "start_seconds": clip["start_seconds"],
            "end_seconds": clip["end_seconds"],
            "ai_score": clip["score"],
            "user_rating": grade,
            "similar_view_as": clip.get("similar_view_as"),
        })
    feedback = {
        "report_sha256_prefix": preview_identifier,
        "rating_type": "human_review_of_ai_previews",
        "ratings": grades,
        "note": "Subjektive Benutzerbewertung. Kein Beweis für korrekte KI-Erkennung.",
    }
    st.download_button(
        "Meine Szenenbewertungen herunterladen (JSON)",
        data=json.dumps(feedback, ensure_ascii=False, indent=2).encode("utf-8"),
        file_name="velocut_szenen_feedback.json",
        mime="application/json",
        key="velocut_feedback_download",
    )

    st.divider()
    st.subheader("🎬 Test-Reel als MP4 erstellen")
    st.caption(
        "Du kannst Szenen oben über ✂️ und die Bild-Zeitleiste kürzen "
        "oder verlängern, sie einzeln abspielen und unten ihre Reihenfolge "
        "festlegen. Geänderte Clips werden beim Reel-Export aus dem "
        "gleichen Originalvideo neu ausgeschnitten. "
        "Die KI-Beschreibungen beziehen sich auf die ursprünglichen Vorschläge. "
        "Aus 2 bis 3 ausgewählten Szenen entsteht ein gemeinsames "
        "9:16-Hochkantvideo (540 × 960 oder 1080 × 1920 Pixel). Die ursprünglichen Bilder "
        "bleiben vollständig sichtbar. Ein weichgezeichneter Hintergrund "
        "ersetzt standardmäßig die schwarzen Balken. "
        "Ohne Ton ist die Standardeinstellung; vorhandener Originalton "
        "kann beim Export ausdrücklich eingeschaltet werden. "
        "Optional verbinden weiche Überblendungen von 0,25 bis 1 Sekunde "
        "die Szenen. Titel, Schlusszeile und ein eigenes PNG-Logo können "
        "ohne neue KI-Analyse ins MP4 eingeblendet werden. "
        "Keine Spracherkennung oder Musikeinblendung."
    )
    reel_order = st.radio(
        "Reihenfolge der Clips im Reel",
        ["Chronologisch", "KI-Rangfolge", "Manuell"],
        horizontal=True,
        key=f"velocut_reel_order_{preview_identifier}",
    )
    reel_transition_label = st.radio(
        "Übergang zwischen den Szenen",
        ["Direkter Schnitt (Standard)", "Weiche Überblendung"],
        horizontal=True,
        key=f"velocut_reel_transition_{preview_identifier}",
        help=(
            "Direkter Schnitt: Szenen wechseln sofort. "
            "Weiche Überblendung: Die letzten Bilder einer Szene "
            "werden mit dem Anfang der nächsten Szene überlagert. "
            "Es sind 0,25, 0,5 oder 1 Sekunde möglich, ohne KI-Kosten."
        ),
    )
    reel_transition_mode = (
        "fade" if reel_transition_label.startswith("Weiche") else "cut"
    )
    reel_fade_duration = 0.5
    if reel_transition_mode == "fade":
        reel_fade_duration = st.selectbox(
            "Dauer der weichen Überblendung",
            options=[0.25, 0.5, 1.0],
            index=1,
            format_func=lambda value: (
                f"{value:.2f}".replace(".", ",") + " Sekunden"
            ),
            key=f"velocut_reel_fade_duration_{preview_identifier}",
            help=(
                "0,25 s = kurzer Übergang, 0,5 s = Standard, "
                "1,0 s = langsamer Übergang. "
                "Jede ausgewählte Szene muss mindestens doppelt "
                "so lang wie die Überblendung sein."
            ),
        )
        st.caption(
            f"Jede Szene muss mindestens {2 * reel_fade_duration:.2f} "
            "Sekunden dauern. Die beiden Szenen überlappen sich beim "
            "Übergang; das Reel wird entsprechend kürzer."
        )
    reel_background_label = st.radio(
        "Darstellung im Hochformat",
        ["Unscharfer Hintergrund (empfohlen)", "Schwarze Balken (klassisch)"],
        horizontal=True,
        key=f"velocut_reel_background_{preview_identifier}",
        help=(
            "Das Originalbild bleibt in beiden Varianten vollständig sichtbar. "
            "Bei unscharfem Hintergrund wird der freie Raum mit einer "
            "weichgezeichneten Version der Aufnahme gefüllt."
        ),
    )
    reel_background_mode = (
        "blur" if reel_background_label.startswith("Unscharfer") else "black"
    )
    reel_audio_label = st.radio(
        "Ton im fertigen Reel",
        ["Ohne Ton (Standard)", "Originalton übernehmen"],
        horizontal=True,
        key=f"velocut_reel_audio_{preview_identifier}",
        help=(
            "Nur der bereits vorhandene Originalton der ausgewählten Clips "
            "wird übernommen. Es findet keine Sprachanalyse statt. "
            "Clips ohne Ton bleiben still."
        ),
    )
    reel_audio_mode = (
        "original" if reel_audio_label.startswith("Originalton") else "mute"
    )
    if reel_audio_mode == "original":
        st.caption(
            "Hinweis: Der Originalton kann Stimmen, Gespräche oder Musik "
            "enthalten. Diese Testfunktion bitte zunächst nur mit "
            "eigenen oder freigegebenen Aufnahmen verwenden."
        )
    st.markdown("##### 🎞️ Exportqualität (Test)")
    reel_quality_label = st.radio(
        "Auflösung des fertigen Reels",
        ["Standard (540 × 960, schneller)", "Hochauflösend (1080 × 1920, Test)"],
        horizontal=True,
        key=f"velocut_reel_quality_{preview_identifier}",
        help=(
            "Die höhere Pixelzahl kann schärfere Texteinblendungen liefern, "
            "aber keine neuen Bilddetails aus den maximal 720 Pixel "
            "großen Szenenvorschauen herstellen. "
            "Der Export dauert länger und benötigt mehr Ressourcen."
        ),
    )
    reel_output_resolution = (
        "full_hd" if reel_quality_label.startswith("Hochauflösend") else "standard"
    )
    reel_source_label = st.radio(
        "Quelle für den fertigen Export",
        [
            "Vorschauclips (schneller, bisheriger Standard)",
            "Originalvideos (mehr Bilddetails, Test)",
        ],
        horizontal=True,
        key=f"velocut_reel_source_{preview_identifier}",
        help=(
            "Mit Originalvideos werden dieselben Szenenzeiten direkt aus den "
            "erneut hochgeladenen Kameraaufnahmen verarbeitet. "
            "Die Reihenfolge und der Dateiinhalt müssen exakt zur Vorschau passen. "
            "Längerer Export, aber keine neue KI-Analyse."
        ),
    )
    reel_from_original = reel_source_label.startswith("Originalvideos")
    originals_match = _uploads_still_match_preview(uploads) if reel_from_original else True
    if reel_from_original:
        st.caption(
            "Echte Bilddetails: direkter Schnitt aus Originaldateien "
            "ohne neue KI-Auswertung. Bei kurzen oder niedrigauflösenden "
            "Quellen werden keine Details künstlich erzeugt. "
            "Die Verarbeitung kann deutlich länger dauern."
        )
        if not originals_match:
            st.warning(
                "Bitte genau dieselben Originalvideos in derselben Reihenfolge "
                "hochladen, die für die Szenen-Vorschau verwendet wurden. "
                "Bis dahin ist der Originalexport gesperrt."
            )
    elif reel_output_resolution == "full_hd":
        st.caption(
            "1080 × 1920 aus verkleinerten Vorschauclips ist Upscaling. "
            "Für zusätzliche Quellbilddetails oben Originalvideos wählen."
        )
    st.markdown("##### ✍️ Texteinblendungen (optional)")
    reel_text_enabled = st.checkbox(
        "Titel und Schlusszeile einblenden",
        value=False,
        key=f"velocut_reel_text_enabled_{preview_identifier}",
        help=(
            "Der Einstiegstitel erscheint am Anfang des Reels, "
            "die Schlusszeile am Ende. Ohne neue KI-Kosten."
        ),
    )
    reel_title_text = ""
    reel_cta_text = ""
    reel_brand_color = None
    reel_brand_color_error = None
    reel_brand_color_signature = None
    reel_design_template = "classic"
    if reel_text_enabled:
        reel_title_text = st.text_input(
            "Titel am Anfang",
            value="",
            max_chars=56,
            placeholder="z. B. Moderne Wohnung mit Bergblick",
            key=f"velocut_reel_title_{preview_identifier}",
        ).strip()
        reel_cta_text = st.text_input(
            "Schlusszeile am Ende",
            value="",
            max_chars=56,
            placeholder="z. B. Jetzt Besichtigung vereinbaren",
            key=f"velocut_reel_cta_{preview_identifier}",
        ).strip()
        st.caption(
            "Jede Einblendung erscheint ungefähr 2 Sekunden lang. "
            "Bei sehr kurzen Reels passt sich die Dauer an. "
            "Die Texte werden lokal ins fertige MP4 geschrieben. "
            "Bitte nur überprüfte Angaben und geeignete eigene Texte verwenden."
        )
        if not reel_title_text and not reel_cta_text:
            st.info("Trage einen Titel oder eine Schlusszeile ein, um Text einzublenden.")
        reel_design_label = st.radio(
            "Designvorlage für Titel und Schlusszeile",
            ["Klassisch (wie bisher)", "Modern (linksbündig)"],
            horizontal=True,
            index=0,
            key=f"velocut_reel_design_{preview_identifier}",
            help=(
                "Klassisch: mittig und vertraut. "
                "Modern: linksbündig, mit etwas kleinerer Schrift "
                "und großzügigeren Abständen. Beide bleiben innerhalb "
                "des Hochkantvideos und funktionieren mit Firmenfarben."
            ),
        )
        reel_design_template = (
            "modern" if reel_design_label.startswith("Modern") else "classic"
        )
        brand_color_enabled = st.checkbox(
            "Firmenfarbe für die Textflächen verwenden",
            value=False,
            key=f"velocut_reel_brand_color_enabled_{preview_identifier}",
            help=(
                "Färbt die Hintergründe von Titel und Schlusszeile. "
                "Schwarze oder weiße Schrift wird automatisch "
                "für gute Lesbarkeit ausgewählt."
            ),
        )
        if brand_color_enabled:
            # Verzicht auf Streamlits dynamisch geladenen ColorPicker:
            # dessen JS-Chunk kann nach einem Cloud-Deploy im Browser-Cache
            # fehlen und das Formular mit "Failed to fetch dynamically
            # imported module" blockieren. Selectbox und Textfeld sind
            # bereits in der laufenden Test-App vorhanden.
            brand_color_presets = {
                "Dunkelblau (#245582)": "#245582",
                "Rot (#AD2436)": "#AD2436",
                "Gold (#F0C020)": "#F0C020",
                "Dunkelgrün (#146B55)": "#146B55",
            }
            chosen_color_name = st.selectbox(
                "Markenfarbe für Titel und Schlusszeile",
                options=[*brand_color_presets, "Eigene Farbe (HEX-Code)"],
                index=0,
                key=f"velocut_reel_brand_color_choice_{preview_identifier}",
            )
            if chosen_color_name == "Eigene Farbe (HEX-Code)":
                chosen_color_value = st.text_input(
                    "Eigene Firmenfarbe (z. B. #245582)",
                    value="#245582",
                    max_chars=7,
                    key=f"velocut_reel_brand_color_hex_{preview_identifier}",
                )
            else:
                chosen_color_value = brand_color_presets[chosen_color_name]
            try:
                reel_brand_color = normalize_brand_color(chosen_color_value)
                reel_brand_color_signature = reel_brand_color
            except ReelExportError as exc:
                reel_brand_color_error = str(exc)
                reel_brand_color_signature = f"invalid:{chosen_color_value}"
                st.error(f"Firmenfarbe korrigieren: {exc}")
            st.caption(
                "Die Farbfläche ist für gute Lesbarkeit vollständig deckend. "
                "Die Schrift wird automatisch schwarz oder weiß. "
                "Das Logo behält seine eigenen Farben."
            )

    st.markdown("##### 🏷️ Firmenlogo (optional)")
    logo_upload = st.file_uploader(
        "Eigenes Logo als PNG hochladen",
        type=["png"],
        accept_multiple_files=False,
        key=f"velocut_reel_logo_{preview_identifier}",
        help=(
            "Transparentes PNG empfohlen, maximal 2 MB und 2048 × 2048 Pixel. "
            "Das Logo erscheint rechts oben während des ganzen Reels "
            "und wird proportional auf maximal 144 × 88 Pixel verkleinert."
        ),
    )
    reel_logo_bytes = None
    reel_logo_error = None
    if logo_upload is not None:
        try:
            if logo_upload.size > MAX_LOGO_BYTES:
                raise ReelExportError("Die Logo-PNG darf höchstens 2 MB groß sein.")
            reel_logo_bytes = normalize_logo_png(logo_upload.getvalue())
            st.image(reel_logo_bytes, caption="Logo-Vorschau", width=120)
            st.caption(
                "Das Logo erscheint oben rechts in jeder Szene. "
                "Das Logo bleibt lokal und wird ohne neue KI-Analyse eingeblendet. "
                "Bitte nur ein eigenes oder zur Nutzung berechtigtes Logo hochladen."
            )
        except ReelExportError as exc:
            reel_logo_error = str(exc)
            st.error(f"Logo korrigieren: {exc}")
    reel_logo_signature = (
        hashlib.sha256(reel_logo_bytes).hexdigest()
        if reel_logo_bytes is not None
        else ("invalid" if logo_upload is not None else None)
    )

    st.markdown("##### 📱 Instagram & TikTok (optional)")
    reel_social_safe = st.checkbox(
        "Texte und Logo vor App-Schaltflächen schützen",
        value=True,
        key=f"velocut_reel_social_safe_{preview_identifier}",
        help=(
            "Verschiebt Texte und Logo in eine konservative gemeinsame "
            "Schutzfläche für Instagram Reels und TikTok. "
            "Die Bildschirmoberflächen können je nach Gerät und "
            "Plattform abweichen. Bitte vor Veröffentlichung prüfen."
        ),
    )
    reel_safe_area_mode = "social" if reel_social_safe else "off"
    if reel_social_safe:
        st.caption(
            "Empfohlen: Schaltflächen rechts, Kopfzeile und untere "
            "Bildbeschreibungen bleiben frei. Das Logo sitzt dann "
            "links oberhalb des Textes. Bei 16:9-Clips liegt der Titel "
            "innerhalb des scharfen Bildbereichs. Andere Bildformate "
            "und die fertige MP4 bitte in Instagram/TikTok prüfen. "
            "Ohne Schutzmodus gilt die bisherige Positionierung."
        )

    order_valid = True
    if reel_order == "Chronologisch":
        selected_for_reel.sort(
            key=lambda pair: (
                pair[1]["source_id"], edited_ranges[pair[0]][0], pair[0]
            )
        )
    elif reel_order == "Manuell" and selected_for_reel:
        st.caption(
            "Manuelle Reihenfolge: Wähle für jede Position eine andere Szene."
        )
        selectable = [number for number, _ in selected_for_reel]
        choices = []
        order_cols = st.columns(len(selectable))
        for position, column in enumerate(order_cols, 1):
            with column:
                choice = st.selectbox(
                    f"Position {position}",
                    options=selectable,
                    index=position - 1,
                    format_func=lambda number: f"Szene {number}",
                    key=f"velocut_manual_order_{preview_identifier}_{position}",
                )
                choices.append(choice)
        if len(set(choices)) != len(choices):
            order_valid = False
            st.error(
                "Eine Szene wurde mehrfach ausgewählt. "
                "Bitte jede Szene genau einmal in die Reihenfolge setzen."
            )
        else:
            selection_by_number = dict(selected_for_reel)
            selected_for_reel = [
                (number, selection_by_number[number]) for number in choices
            ]

    edits_for_reel = [
        ClipEdit(
            source_id=clip["source_id"],
            start_seconds=edited_ranges[number][0],
            end_seconds=edited_ranges[number][1],
            suggested_start=clip["start_seconds"],
            suggested_end=clip["end_seconds"],
            mp4_bytes=clip["mp4_bytes"],
        )
        for number, clip in selected_for_reel
    ]
    edit_error = None
    if len(edits_for_reel) >= 2:
        try:
            validate_manual_edits(edits_for_reel)
            preview_segments = [
                ReelSegment(
                    source_id=edit.source_id,
                    start_seconds=edit.start_seconds,
                    end_seconds=edit.end_seconds,
                    mp4_bytes=edit.mp4_bytes,
                )
                for edit in edits_for_reel
            ]
            estimated_seconds = expected_reel_duration(
                preview_segments,
                transition_mode=reel_transition_mode,
                fade_duration_seconds=reel_fade_duration,
            )
        except (EditorError, ReelExportError) as exc:
            edit_error = str(exc)
            st.error(f"Schnittauswahl korrigieren: {exc}")

    selected_edits_signature = [
        (
            number, round(edit.start_seconds, 4),
            round(edit.end_seconds, 4),
        )
        for (number, _), edit in zip(selected_for_reel, edits_for_reel)
    ]
    reel_signature = hashlib.sha256(
        json.dumps(
            [
                preview_identifier, reel_order, reel_background_mode,
                reel_audio_mode, reel_transition_mode,
                reel_fade_duration, reel_title_text, reel_cta_text,
                reel_brand_color_signature, reel_design_template,
                reel_safe_area_mode, reel_output_resolution,
                "original" if reel_from_original and originals_match else (
                    "invalid_originals" if reel_from_original else "preview"
                ), reel_logo_signature, selected_edits_signature,
            ],
            ensure_ascii=True,
        ).encode("utf-8")
    ).hexdigest()
    if len(selected_for_reel) < 2:
        st.info("Für das Test-Reel bitte mindestens zwei Szenen auswählen.")
    elif not edit_error and order_valid:
        st.caption(
            f"Gewählt: {len(selected_for_reel)} Clips, "
            f"Reel mit {reel_transition_label.lower()} "
            f"{f'({reel_fade_duration:.2f} s)' if reel_transition_mode == 'fade' else ''} "
            f"ungefähr {estimated_seconds:.2f} Sekunden lang."
        )
        if any(edit.changed for edit in edits_for_reel):
            st.caption(
                "Geänderte Ausschnitte werden ohne KI-Aufruf aus den "
                "ursprünglichen Uploads neu gerendert. Eine unerkannte "
                "weiche Blende ist weiterhin möglich."
            )

    if st.button(
        "🎬 Ausgewählte Clips zu einem Reel verbinden",
        disabled=(
            len(selected_for_reel) < 2 or not order_valid
            or edit_error is not None or reel_logo_error is not None
            or reel_brand_color_error is not None
            or not originals_match
        ),
        key=f"velocut_reel_render_{preview_identifier}",
    ):
        with st.spinner("Die ausgewählten Szenen werden lokal zu einem MP4 zusammengesetzt ..."):
            try:
                render_options = dict(
                    background_mode=reel_background_mode,
                    audio_mode=reel_audio_mode,
                    transition_mode=reel_transition_mode,
                    fade_duration_seconds=reel_fade_duration,
                    title_text=reel_title_text,
                    cta_text=reel_cta_text,
                    logo_png_bytes=reel_logo_bytes,
                    brand_color=reel_brand_color,
                    design_template=reel_design_template,
                    safe_area_mode=reel_safe_area_mode,
                    output_resolution=reel_output_resolution,
                    timeout_seconds=(
                        300 if reel_from_original else
                        200 if reel_output_resolution == "full_hd" else 100
                    ),
                )
                if reel_from_original:
                    # Der Hashvergleich verhindert eine stille Vermischung von
                    # Vorschauzeiten und einem anderen Originalvideo.
                    if not _uploads_still_match_preview(uploads):
                        raise EditorError(
                            "Originalvideos stimmen nicht mehr mit der Vorschau überein."
                        )
                    with tempfile.TemporaryDirectory(
                        prefix="velocut_original_reel_"
                    ) as directory:
                        original_paths = _write_uploaded_videos(uploads, directory)
                        validate_original_export_edits(edits_for_reel, original_paths)
                        # Für den Originalexport die gewählten Zeitintervalle
                        # direkt weiterreichen, nicht erneut 720px-MP4s rendern.
                        segments = [
                            ReelSegment(
                                edit.source_id, edit.start_seconds,
                                edit.end_seconds, edit.mp4_bytes,
                            )
                            for edit in edits_for_reel
                        ]
                        output = render_test_reel(
                            segments, original_video_paths=original_paths,
                            **render_options,
                        )
                else:
                    if any(edit.changed for edit in edits_for_reel):
                        if not _uploads_still_match_preview(uploads):
                            raise EditorError(
                                "Die Originalvideos wurden seit der Vorschau "
                                "ausgetauscht oder entfernt. Für neue Schnitte "
                                "bitte die Vorschau mit den passenden Uploads "
                                "nochmals erstellen."
                            )
                        with tempfile.TemporaryDirectory(
                            prefix="velocut_edit_"
                        ) as directory:
                            original_paths = _write_uploaded_videos(uploads, directory)
                            segments = prepare_edited_segments(
                                edits_for_reel, original_paths
                            )
                    else:
                        segments = prepare_edited_segments(edits_for_reel)
                    output = render_test_reel(segments, **render_options)
                st.session_state["velocut_reel_bytes"] = output
                st.session_state["velocut_reel_signature"] = reel_signature
                st.success(
                    "Test-Reel erstellt. Du kannst es unten ansehen und herunterladen."
                )
            except (ReelExportError, EditorError) as exc:
                st.error(f"Reel-Export nicht möglich: {exc}")
            except Exception as exc:
                st.error(
                    "Reel-Export fehlgeschlagen "
                    f"({type(exc).__name__}). Bitte geschützte Serverlogs prüfen."
                )

    if (
        st.session_state.get("velocut_reel_signature") == reel_signature
        and st.session_state.get("velocut_reel_bytes")
    ):
        reel_bytes = st.session_state["velocut_reel_bytes"]
        st.video(reel_bytes, format="video/mp4")
        st.download_button(
            "⬇️ Test-Reel als MP4 herunterladen",
            data=reel_bytes,
            file_name=(
                f"velocut_test_reel_9x16_{reel_background_mode}_"
                f"{reel_audio_mode}_{reel_transition_mode}"
                f"{f'_{int(reel_fade_duration * 100):03d}cs' if reel_transition_mode == 'fade' else ''}"
                f"{'_text' if reel_title_text or reel_cta_text else ''}"
                f"{'_brand' if reel_brand_color is not None else ''}"
                f"{'_modern' if reel_design_template == 'modern' else ''}"
                f"{'_social' if reel_safe_area_mode == 'social' else ''}"
                f"{'_logo' if reel_logo_bytes is not None else ''}"
                f"{'_1080p' if reel_output_resolution == 'full_hd' else ''}"
                f"{'_original' if reel_from_original else ''}.mp4"
            ),
            mime="video/mp4",
            key=f"velocut_reel_download_{preview_identifier}",
        )

        # Freiwilliger Test nach erfolgreichem Export, nicht Teil des
        # Schnitt-/Analyseablaufs. Kein Speichern in einer Datenbank.
        with st.expander("🧪 Freiwilliger Markttest (ca. 2 Minuten)"):
            st.caption(
                "Hilf uns zu prüfen, ob VeloCut für kleine Betriebe nützlich ist. "
                "Antworten kannst du selbst als JSON herunterladen; "
                "es erfolgt keine automatische Weitergabe. "
                "Bitte keine Namen, Kontaktdaten oder Kundendaten eingeben."
            )
            pilot_key = reel_signature[:16]
            pilot_group = st.selectbox(
                "Zu welcher Gruppe gehörst du?",
                ["Bitte auswählen", *PILOT_GROUPS],
                key=f"velocut_pilot_group_{pilot_key}",
            )
            pilot_completion = st.selectbox(
                "Konntest du ohne fremde Hilfe ein Reel erstellen?",
                ["Bitte auswählen", *USABILITY_RESULTS],
                key=f"velocut_pilot_completion_{pilot_key}",
            )
            pilot_usefulness = st.selectbox(
                "Wie nützlich ist das fertige Reel? (1 = nicht, 5 = sehr)",
                ["Bitte bewerten", 1, 2, 3, 4, 5],
                key=f"velocut_pilot_usefulness_{pilot_key}",
            )
            pilot_scene_quality = st.selectbox(
                "Wie gut wurden die Szenen ausgewählt? (1–5)",
                ["Bitte bewerten", 1, 2, 3, 4, 5],
                key=f"velocut_pilot_scenes_{pilot_key}",
            )
            pilot_simplicity = st.selectbox(
                "Wie einfach war die Bedienung? (1–5)",
                ["Bitte bewerten", 1, 2, 3, 4, 5],
                key=f"velocut_pilot_simplicity_{pilot_key}",
            )
            pilot_paid_trial = st.selectbox(
                "Würdest du einen kostenpflichtigen VeloCut-Test erwägen?",
                ["Bitte auswählen", *PAID_TRIAL_CHOICES],
                key=f"velocut_pilot_paid_{pilot_key}",
                help="Eine Antwort hier ist noch keine tatsächliche Kaufzusage.",
            )
            pilot_price = st.selectbox(
                "Was wäre ein denkbarer Monatspreis? (freiwillige Selbsteinschätzung)",
                PRICE_BANDS,
                key=f"velocut_pilot_price_{pilot_key}",
            )
            pilot_note = st.text_area(
                "Was hat gefehlt oder gestört? (optional, max. 400 Zeichen)",
                max_chars=400,
                key=f"velocut_pilot_note_{pilot_key}",
            )
            pilot_complete = (
                pilot_group in PILOT_GROUPS
                and pilot_completion in USABILITY_RESULTS
                and type(pilot_usefulness) is int
                and type(pilot_scene_quality) is int
                and type(pilot_simplicity) is int
                and pilot_paid_trial in PAID_TRIAL_CHOICES
            )
            if pilot_complete:
                pilot_data = build_pilot_feedback(
                    group=pilot_group,
                    completion=pilot_completion,
                    usefulness=pilot_usefulness,
                    scene_quality=pilot_scene_quality,
                    simplicity=pilot_simplicity,
                    paid_trial=pilot_paid_trial,
                    monthly_price=pilot_price,
                    note=pilot_note,
                )
                feedback_json = json.dumps(
                    pilot_data, ensure_ascii=False, indent=2,
                ).encode("utf-8")
            else:
                feedback_json = b""
                st.caption("Bitte die sechs Pflichtfragen beantworten.")
            st.download_button(
                "⬇️ Testfeedback als JSON herunterladen",
                data=feedback_json,
                file_name="velocut_pilot_feedback.json",
                mime="application/json",
                disabled=not pilot_complete,
                key=f"velocut_pilot_download_{pilot_key}",
            )
