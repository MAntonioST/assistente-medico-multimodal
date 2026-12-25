from collections.abc import Sequence

from assistente_medico.application.ports.outbound.anomaly_detector import AnomalyDetector
from assistente_medico.domain.anomaly_candidate import AnomalyCandidate
from assistente_medico.domain.vital_measurement import VitalMeasurement


class AnalyzeVitalMeasurements:
    """Orquestra a avaliação de medições por uma porta de detecção."""

    def __init__(self, detector: AnomalyDetector) -> None:
        self._detector = detector

    def execute(
        self, measurements: Sequence[VitalMeasurement]
    ) -> tuple[AnomalyCandidate, ...]:
        """Retorna candidatos a anomalia para revisão humana."""
        findings = (
            self._detector.detect(measurement) for measurement in measurements
        )
        return tuple(finding for finding in findings if finding is not None)
