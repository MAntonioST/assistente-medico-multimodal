from collections.abc import Mapping
from math import isfinite

from assistente_medico.domain.anomaly_candidate import AnomalyCandidate
from assistente_medico.domain.vital_measurement import VitalMeasurement

Bounds = tuple[float | None, float | None]


class ConfiguredRangeAnomalyDetector:
    """Aplica limites fornecidos pela configuração, sem faixas clínicas embutidas."""

    def __init__(self, bounds_by_metric: Mapping[str, Bounds]) -> None:
        self._bounds_by_metric = dict(bounds_by_metric)
        for metric, (lower, upper) in self._bounds_by_metric.items():
            if not metric.strip():
                raise ValueError("a métrica da configuração não pode ser vazia")
            if lower is None and upper is None:
                raise ValueError(f"configure ao menos um limite para {metric}")
            if lower is not None and not isfinite(lower):
                raise ValueError(f"limite inferior inválido para {metric}")
            if upper is not None and not isfinite(upper):
                raise ValueError(f"limite superior inválido para {metric}")
            if lower is not None and upper is not None and lower > upper:
                raise ValueError(f"limites invertidos para {metric}")

    def detect(self, measurement: VitalMeasurement) -> AnomalyCandidate | None:
        """Marca valores fora dos limites didáticos configurados."""
        if measurement.metric not in self._bounds_by_metric:
            raise ValueError(f"não há limites configurados para {measurement.metric}")

        lower, upper = self._bounds_by_metric[measurement.metric]
        if lower is not None and measurement.value < lower:
            return AnomalyCandidate(
                measurement, f"valor abaixo do limite configurado ({lower})"
            )
        if upper is not None and measurement.value > upper:
            return AnomalyCandidate(
                measurement, f"valor acima do limite configurado ({upper})"
            )
        return None
