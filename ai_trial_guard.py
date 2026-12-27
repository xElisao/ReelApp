"""Kostenbremse fuer einen kontrollierten, einzelnen Entwickler-KI-Smoketest.

Die einmalige Serverprozess-Sperre ist nur eine lokale Sicherung und
KEIN dauerhafter Budget-/Quota-Speicher. Unabhaengig davon muss der
Betreiber vor Freischaltung einen getrennten API-Key mit erzwungenem
Ausgabenlimit einrichten; dessen Durchsetzung kann verzoegert wirken.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from threading import Lock


MAX_AI_TRIAL_VIDEO_SECONDS = 30.0
MAX_AI_TRIAL_VIDEO_BYTES = 30 * 1024 * 1024
MAX_AI_TRIAL_INSTRUCTION_LENGTH = 240


class AITrialLimitError(ValueError):
    """Freigabe- oder Video-Limit vor jedem API-Aufruf verletzt."""


def validate_trial_inputs(
    *, video_sizes: list[int], duration_seconds: float,
    instruction: str, refine: bool,
) -> None:
    """Fail closed: nur 1 Video, 30 Sekunden, keine Detail-KI."""
    if len(video_sizes) != 1:
        raise AITrialLimitError(
            "Fuer den ersten KI-Test bitte genau ein Originalvideo waehlen."
        )
    if video_sizes[0] <= 0 or video_sizes[0] > MAX_AI_TRIAL_VIDEO_BYTES:
        raise AITrialLimitError(
            "Fuer den ersten KI-Test darf die MP4 hoechstens 30 MB gross sein."
        )
    if not 0 < duration_seconds <= MAX_AI_TRIAL_VIDEO_SECONDS:
        raise AITrialLimitError(
            "Fuer den ersten KI-Test muss das Video hoechstens 30 Sekunden lang sein."
        )
    if not isinstance(instruction, str) or not instruction.strip():
        raise AITrialLimitError("Bitte einen kurzen eigenen Wunsch eingeben.")
    if len(instruction) > MAX_AI_TRIAL_INSTRUCTION_LENGTH:
        raise AITrialLimitError("Bitte den Wunsch auf 240 Zeichen kuerzen.")
    if refine:
        raise AITrialLimitError(
            "Bitte 'Interessante Stellen genauer untersuchen' deaktivieren: "
            "die Detail-KI ist im Kostentest gesperrt."
        )


@dataclass
class ProcessLocalTrialGate:
    """Erlaubt hoechstens einen Start pro laufendem Python-Prozess.

    Neustart der Staging-Instanz setzt den Zustand zurueck.
    Deshalb niemals als verlaessliches Ausgabenlimit bewerben.
    """

    attempted: bool = False
    lock: Lock = field(default_factory=Lock)

    def reserve(self) -> bool:
        with self.lock:
            if self.attempted:
                return False
            self.attempted = True
            return True
