"""Strikt getrennter Entwickler-/Pilot-Zugang für VeloCut-Staging.

Pilotpasswörter sind optional und werden ausschließlich aus Streamlit-Secrets
gelesen. Im Pilotmodus ist die OpenAI-Analyse im Aufrufer deaktiviert.
Keine Passwörter, Zugangsnummern oder Hashes werden in GitHub gespeichert.
"""

from __future__ import annotations

import hashlib
import hmac
from collections import Counter
from collections.abc import Sequence

MIN_PILOT_SECRET_LENGTH = 20
MAX_PILOT_SLOTS = 3


def _secure_equals(a: str, b: str) -> bool:
    """Vergleicht nur SHA256-Digests mit konstanter Länge."""
    return hmac.compare_digest(
        hashlib.sha256(a.encode("utf-8")).digest(),
        hashlib.sha256(b.encode("utf-8")).digest(),
    )


def allowed_pilot_passwords(
    developer_password: str,
    proposed: Sequence[str],
) -> dict[int, str]:
    """Nur eindeutige, starke und vom Entwicklerpasswort getrennte Secrets.

    Ungültige oder doppelte Pilot-Zugänge werden stillschweigend *nicht*
    aktiviert. Es gibt keine Default-Passwörter und keine Freigabe über
    sichtbare Benutzereingaben.
    """
    if not isinstance(developer_password, str) or len(developer_password) < 16:
        return {}
    if isinstance(proposed, (str, bytes)) or not isinstance(proposed, (list, tuple)):
        return {}
    if len(proposed) > MAX_PILOT_SLOTS:
        return {}
    valid = {
        index: password
        for index, password in enumerate(proposed, start=1)
        if isinstance(password, str)
        and len(password) >= MIN_PILOT_SECRET_LENGTH
        and not _secure_equals(password, developer_password)
    }
    counts = Counter(valid.values())
    return {
        index: password
        for index, password in valid.items()
        if counts[password] == 1
    }


def authorize_access(
    entered: str,
    developer_password: str,
    pilot_passwords: dict[int, str],
) -> str | None:
    """Gibt nur 'developer', 'pilot:1' usw. oder None zurück."""
    if not isinstance(entered, str) or not entered:
        return None
    if isinstance(developer_password, str) and len(developer_password) >= 16:
        if _secure_equals(entered, developer_password):
            return "developer"
    if not isinstance(pilot_passwords, dict):
        return None
    for slot, password in pilot_passwords.items():
        if slot in (1, 2, 3) and isinstance(password, str):
            if _secure_equals(entered, password):
                return f"pilot:{slot}"
    return None


def auth_fingerprint(
    role: str | None,
    developer_password: str,
    pilot_passwords: dict[int, str],
) -> str | None:
    """Sessiongültigkeit bei Passwortänderung serverseitig widerrufen."""
    if role == "developer" and isinstance(developer_password, str) and len(developer_password) >= 16:
        password = developer_password
    elif isinstance(role, str) and role.startswith("pilot:"):
        try:
            slot = int(role.split(":", 1)[1])
        except ValueError:
            return None
        password = pilot_passwords.get(slot) if slot in (1, 2, 3) else None
    else:
        return None
    if not isinstance(password, str) or not password:
        return None
    return hashlib.sha256(password.encode("utf-8")).hexdigest()
