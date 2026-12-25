from typing import Protocol

from assistente_medico.domain.anomaly_candidate import AnomalyCandidate
from assistente_medico.domain.vital_measurement import VitalMeasurement


class AnomalyDetector(Protocol):
    """Porta para algoritmos de detecção substituíveis."""

    def detect(self, measurement: VitalMeasurement) -> AnomalyCandidate | None:
        """Avalia uma medição e retorna um achado revisável, se houver."""
