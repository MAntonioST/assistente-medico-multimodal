from dataclasses import dataclass
from datetime import datetime
from math import isfinite


@dataclass(frozen=True, slots=True)
class VitalMeasurement:
    """Representa uma medição observada, sem inferir significado clínico."""

    metric: str
    value: float
    unit: str
    observed_at: datetime

    def __post_init__(self) -> None:
        if not self.metric.strip():
            raise ValueError("metric não pode ser vazia")
        if not self.unit.strip():
            raise ValueError("unit não pode ser vazia")
        if not isfinite(self.value):
            raise ValueError("value deve ser um número finito")
