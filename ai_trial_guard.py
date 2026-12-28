"""Kostenbremse fuer einen kontrollierten, einzelnen Entwickler-KI-Smoketest.

Die einmalige Serverprozess-Sperre ist nur eine lokale Sicherung und
KEIN dauerhafter Budget-/Quota-Speicher. Unabhaengig davon muss der
Betreiber vor Freischaltung einen getrennten API-Key mit erzwungenem
Ausgabenlimit einrichten; dessen Durchsetzung kann verzoegert wirken.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from math import isfinite
from typing import Sequence
from threading import Lock


MAX_AI_TRIAL_VIDEOS = 3
MAX_AI_TRIAL_VIDEO_SECONDS = 60.0
MAX_AI_TRIAL_VIDEO_BYTES = 30 * 1024 * 1024
MAX_AI_TRIAL_TOTAL_BYTES = 75 * 1024 * 1024
MAX_AI_TRIAL_INSTRUCTION_LENGTH = 240


class AITrialLimitError(ValueError):
    """Freigabe- oder Video-Limit vor jedem API-Aufruf verletzt."""


def validate_trial_inputs(
    *, video_sizes: Sequence[int], video_durations_seconds: Sequence[float],
    instruction: str, refine: bool,
) -> None:
    """Fail closed: 1-3 Videos je bis 60 s / 30 MB, gesamt 75 MB.

    Diese Grenzen betreffen nur den entwicklerinternen KI-Smoke-Test.
    Sie gelten VOR allen API-Aufrufen; eine harte Ausgabengrenze
    auf OpenAI-Projektebene bleibt separat erforderlich.
    """
    if not 1 <= len(video_sizes) <= MAX_AI_TRIAL_VIDEOS:
        raise AITrialLimitError("Fuer den KI-Test bitte 1 bis 3 Originalvideos waehlen.")
    if len(video_durations_seconds) != len(video_sizes):
        raise AITrialLimitError("Fuer jedes Video muss eine Pruefdauer vorliegen.")
    if any(
        type(size) is not int or size <= 0 or size > MAX_AI_TRIAL_VIDEO_BYTES
        for size in video_sizes
    ):
        raise AITrialLimitError("Jedes Originalvideo darf hoechstens 30 MB gross sein.")
    if sum(video_sizes) > MAX_AI_TRIAL_TOTAL_BYTES:
        raise AITrialLimitError("Alle Videos zusammen duerfen hoechstens 75 MB gross sein.")
    if any(
        isinstance(duration, bool)
        or not isinstance(duration, (int, float))
        or not isfinite(duration)
        or not 0 < duration <= MAX_AI_TRIAL_VIDEO_SECONDS
        for duration in video_durations_seconds
    ):
        raise AITrialLimitError("Jedes Video muss zwischen 0 und 60 Sekunden lang sein.")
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
