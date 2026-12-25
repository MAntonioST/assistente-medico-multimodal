from datetime import UTC, datetime

import pytest

from assistente_medico.adapters.anomaly_detection.configured_range_detector import (
    ConfiguredRangeAnomalyDetector,
)
from assistente_medico.application.use_cases.analyze_vital_measurements import (
    AnalyzeVitalMeasurements,
)
from assistente_medico.domain.vital_measurement import VitalMeasurement


def measurement(metric: str, value: float) -> VitalMeasurement:
    return VitalMeasurement(
        metric=metric,
        value=value,
        unit="unidade-demonstrativa",
        observed_at=datetime(2026, 1, 1, tzinfo=UTC),
    )


def test_detector_returns_candidate_when_measurement_exceeds_configured_bound() -> None:
    detector = ConfiguredRangeAnomalyDetector({"demo": (0.0, 10.0)})

    result = detector.detect(measurement("demo", 11.0))

    assert result is not None
    assert result.measurement.value == 11.0
    assert "acima do limite configurado" in result.reason


def test_detector_returns_no_candidate_inside_configured_bounds() -> None:
    detector = ConfiguredRangeAnomalyDetector({"demo": (0.0, 10.0)})

    result = detector.detect(measurement("demo", 10.0))

    assert result is None


def test_detector_rejects_measurement_without_configured_rule() -> None:
    detector = ConfiguredRangeAnomalyDetector({"demo": (0.0, 10.0)})

    with pytest.raises(ValueError, match="não há limites configurados"):
        detector.detect(measurement("other", 5.0))


def test_use_case_uses_injected_detector_and_returns_findings() -> None:
    detector = ConfiguredRangeAnomalyDetector({"demo": (0.0, 10.0)})
    use_case = AnalyzeVitalMeasurements(detector)

    findings = use_case.execute([measurement("demo", 11.0), measurement("demo", 5.0)])

    assert len(findings) == 1
    assert findings[0].measurement.value == 11.0


def test_measurement_rejects_non_finite_values() -> None:
    with pytest.raises(ValueError, match="número finito"):
        measurement("demo", float("nan"))
