"""Datensparsame Fehlerdiagnose fuer echte KI-Aufrufe.

Nur festgelegte HTTP-Statuscodes oder lokale Fehlerkategorien anzeigen.
Niemals den String einer OpenAI-Ausnahme weiterreichen: Er kann
Anfrageinhalte, Account-IDs oder andere vertrauliche Daten enthalten.
"""

from __future__ import annotations

import json


_HTTP_MESSAGES = {
    400: "HTTP 400: Anfrage abgelehnt. Modell und Anfrageformat pruefen.",
    401: "HTTP 401: API-Schluessel abgewiesen. Testprojekt und Secret pruefen.",
    403: "HTTP 403: API-Berechtigung verweigert. Chat Completions und Modellzugriff pruefen.",
    404: "HTTP 404: Modell oder API-Endpunkt nicht gefunden.",
    408: "HTTP 408: Anfragezeitlimit beim API-Dienst.",
    429: "HTTP 429: Rate-, Kontingent- oder Ausgabenlimit erreicht.",
    500: "HTTP 500: Fehler beim API-Dienst.",
    502: "HTTP 502: Fehler am API-Gateway.",
    503: "HTTP 503: API-Dienst nicht verfuegbar.",
    504: "HTTP 504: Zeitueberschreitung am API-Gateway.",
}


def safe_goal_error_diagnosis(exc: BaseException) -> str:
    """Ursache rekursiv suchen, nur sichere Klassen/Statuscodes zeigen.

    Das urspruengliche GoalParsingError verdeckt die OpenAI-Exception
    normalerweise ueber __cause__. Diese Methode fuehrt KEINE API-Anfrage aus.
    """
    cause: BaseException = exc
    seen = {id(exc)}
    for _ in range(5):
        next_exc = getattr(cause, "__cause__", None)
        if not isinstance(next_exc, BaseException) or id(next_exc) in seen:
            break
        seen.add(id(next_exc))
        cause = next_exc

    status = getattr(cause, "status_code", None)
    if type(status) is int and 400 <= status <= 599:
        return _HTTP_MESSAGES.get(
            status,
            f"HTTP {status}: API-Anfrage abgewiesen. Projekt und Zugriff pruefen.",
        )

    kind = type(cause).__name__
    if kind in {"APIConnectionError", "APITimeoutError", "ConnectError", "ReadTimeout"}:
        return "Verbindungs- oder Zeitlimitfehler vor der fertigen API-Antwort."
    if isinstance(cause, (json.JSONDecodeError, KeyError, TypeError, ValueError)):
        return (
            "KI-Antwort konnte nicht als erwartetes JSON verarbeitet werden. "
            "Moeglicherweise fehlen Felder oder erlaubte Tags."
        )
    if kind in {"AuthenticationError", "PermissionDeniedError", "RateLimitError"}:
        return (
            "API-Zugangsfehler ("
            + kind
            + "). Bitte Schluessel, Berechtigungen und Limits pruefen."
        )
    return "Ursache nicht eindeutig einordenbar. Bitte keine neue Analyse starten."
