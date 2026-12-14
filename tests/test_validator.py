from src.telemetry import ModuleReading, load_sample_readings
from src.validator import evaluate_module, summarize_batch


def test_healthy_module_passes():
    r = ModuleReading("HBM4E-001", "HBM4E", "Boise", 72.5, 1280.0, 1e-13)
    res = evaluate_module(r)
    assert res["passed"] is True
    assert res["failures"] == []


def test_over_temp_module_fails():
    r = ModuleReading("HBM4E-002", "HBM4E", "Hiroshima", 91.2, 1190.0, 1e-13)
    res = evaluate_module(r)
    assert res["passed"] is False
    assert any("thermal_limit_exceeded" in f for f in res["failures"])


def test_batch_summary_counts():
    summary = summarize_batch(load_sample_readings())
    assert summary["total"] == 4
    assert summary["passed"] + summary["failed"] == 4


def test_exact_max_temp_boundary_passes():
    r = ModuleReading("HBM4E-004", "HBM4E", "Boise", 85.0, 1250.0, 1e-13)
    res = evaluate_module(r)
    assert res["passed"] is True
    assert res["failures"] == []
