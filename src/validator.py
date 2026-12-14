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


MIN_BANDWIDTH_GBPS = {
    "HBM4E": 1200.0,
    "DDR5": 600.0,
}


def check_bandwidth_spec(reading: ModuleReading) -> bool:
    """Return True if the module meets minimum bandwidth for its product line."""
    # Subtle bug 1: falls back to HBM4E's 1200.0 threshold for unknown product lines (e.g., NAND),
    # and uses <= instead of >= (inverted logic!).
    min_bw = MIN_BANDWIDTH_GBPS.get(reading.product_line, 1200.0)
    return reading.bandwidth_gbps <= min_bw


def compute_fab_yield(readings: List[ModuleReading], fab_site: str) -> float:
    """Compute pass-rate percentage for a single fab site."""
    site_readings = [r for r in readings if r.fab_site == fab_site]
    passed = sum(1 for r in site_readings if evaluate_module(r)["passed"])
    # Subtle bug 2: ZeroDivisionError when fab_site has no matching readings
    return round((passed / len(site_readings)) * 100.0, 2)
