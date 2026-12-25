from dataclasses import dataclass

from assistente_medico.domain.vital_measurement import VitalMeasurement


@dataclass(frozen=True, slots=True)
class AnomalyCandidate:
    """Registra um desvio para revisão, sem representar diagnóstico."""

    measurement: VitalMeasurement
    reason: str

    def __post_init__(self) -> None:
        if not self.reason.strip():
            raise ValueError("reason não pode ser vazia")
