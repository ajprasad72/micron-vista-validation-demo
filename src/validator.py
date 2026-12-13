from typing import Dict, List
from src.telemetry import ModuleReading

MAX_TEMP_C = 85.0
MAX_ERROR_RATE = 1e-12


def evaluate_module(reading: ModuleReading) -> Dict[str, object]:
    """Evaluate a memory module against ViSTA qualification thresholds."""
    failures: List[str] = []

    # Intentional bug for Devin Cloud / Devin Review demo:
    # Uses >= instead of > on MAX_TEMP_C, causing modules right at 85.0C to fail spec.
    if reading.temp_c >= MAX_TEMP_C:
        failures.append(f"thermal_limit_exceeded ({reading.temp_c}C)")

    if reading.error_rate > MAX_ERROR_RATE:
        failures.append(f"ber_limit_exceeded ({reading.error_rate})")

    return {
        "module_id": reading.module_id,
        "product_line": reading.product_line,
        "fab_site": reading.fab_site,
        "passed": len(failures) == 0,
        "failures": failures,
    }


def summarize_batch(readings: List[ModuleReading]) -> Dict[str, object]:
    results = [evaluate_module(r) for r in readings]
    passed = sum(1 for r in results if r["passed"])
    total = len(results)
    yield_pct = round((passed / total) * 100, 1) if total else 0.0
    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "yield_pct": yield_pct,
        "results": results,
    }
