"""Strenger Abgleich zwischen manueller Hotel-Demo-JSON und geprüfter MP4.

Nur für das konkrete Demo-Format. Echte KI-Analyseberichte werden nicht
berührt. Keine Datenübertragung und kein OpenAI-Aufruf.
"""

from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping, Sequence

from preview_clips import PreviewError

DEMO_MODE = "manual_demo_time_windows_no_ai"


def validate_hotel_demo_video(report: Mapping, uploads: Sequence) -> None:
    """Prüft die Video-Bytes, bevor manuelle Demo-Zeiten gerendert werden."""
    if report.get("mode") != DEMO_MODE:
        return
    source = report.get("source_video")
    sha = source.get("sha256") if isinstance(source, dict) else None
    if not isinstance(sha, str) or re.fullmatch(r"[a-f0-9]{64}", sha) is None:
        raise PreviewError(
            "Die manuelle Demo-JSON enthält keinen gültigen Originalvideo-Fingerabdruck."
        )
    if not uploads or len(uploads) != 1:
        raise PreviewError("Die manuelle Hotel-Demo erwartet genau ein passendes Video.")
    try:
        actual = hashlib.sha256(uploads[0].getbuffer()).hexdigest()
    except (AttributeError, TypeError, ValueError) as exc:
        raise PreviewError("Die Hotel-Demo-Videodatei konnte nicht geprüft werden.") from exc
    if actual != sha:
        raise PreviewError(
            "Video und Demo-JSON passen nicht zusammen. Bitte exakt die "
            "bereits geprüfte Pexels-MP4 5498751 verwenden."
        )
