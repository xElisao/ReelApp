"""Datensparsame, lokal herunterladbare Marktpilot-Rückmeldung.

Kein Netzwerk, keine Nutzerdatenbank und keine OpenAI-Nutzung.
"""

from __future__ import annotations

SCHEMA_VERSION = 1
PILOT_GROUPS = (
    "Ferienunterkunft / kleines Hotel",
    "Anderes kleines Unternehmen",
    "Privatperson",
)
USABILITY_RESULTS = (
    "Ohne Hilfe abgeschlossen",
    "Mit Hilfe abgeschlossen",
    "Nicht abgeschlossen",
)
PAID_TRIAL_CHOICES = ("Ja", "Vielleicht", "Nein")
PRICE_BANDS = ("Keine Angabe", "0 €", "1–9 €", "10–19 €", "20–39 €", "40 € oder mehr")
MAX_NOTE_LENGTH = 400


def build_pilot_feedback(
    *,
    group: str,
    completion: str,
    usefulness: int,
    scene_quality: int,
    simplicity: int,
    paid_trial: str,
    monthly_price: str,
    note: str = "",
) -> dict:
    """Prüft Pilotantworten; enthält keine Upload- oder Session-IDs.

    Eine positive Kaufabsicht ist keine tatsächliche Zahlungszusage.
    """
    if group not in PILOT_GROUPS:
        raise ValueError("Bitte eine gültige Nutzergruppe wählen.")
    if completion not in USABILITY_RESULTS:
        raise ValueError("Bitte angeben, ob der Ablauf ohne Hilfe möglich war.")
    for name, value in (
        ("Nützlichkeit", usefulness),
        ("Szenenauswahl", scene_quality),
        ("Einfachheit", simplicity),
    ):
        if type(value) is not int or not 1 <= value <= 5:
            raise ValueError(f"{name} muss von 1 bis 5 bewertet werden.")
    if paid_trial not in PAID_TRIAL_CHOICES:
        raise ValueError("Bitte den kostenpflichtigen Test bewerten.")
    if monthly_price not in PRICE_BANDS:
        raise ValueError("Ungültige Preisangabe.")
    if not isinstance(note, str) or len(note.strip()) > MAX_NOTE_LENGTH:
        raise ValueError("Die freiwillige Anmerkung darf höchstens 400 Zeichen enthalten.")
    return {
        "schema_version": SCHEMA_VERSION,
        "product": "VeloCut 2.0",
        "pilot_group": group,
        "completion": completion,
        "ratings_1_to_5": {
            "usefulness": usefulness,
            "scene_selection": scene_quality,
            "ease_of_use": simplicity,
        },
        "would_consider_paid_trial": paid_trial,
        "monthly_price_band_self_reported": monthly_price,
        "optional_note": note.strip(),
        "interpretation_note": (
            "Selbstauskunft; keine Zahlung oder bestätigte Kundengewinnung. "
            "Keine Videoidentifikatoren absichtlich erfasst."
        ),
    }
