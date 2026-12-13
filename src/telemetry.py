from dataclasses import dataclass
from typing import List


@dataclass
class ModuleReading:
    module_id: str
    product_line: str  # e.g., HBM4E, DDR5, NAND
    fab_site: str      # e.g., Boise, Hiroshima, Taichung
    temp_c: float
    bandwidth_gbps: float
    error_rate: float


def load_sample_readings() -> List[ModuleReading]:
    return [
        ModuleReading("HBM4E-001", "HBM4E", "Boise", 72.5, 1280.0, 1e-13),
        ModuleReading("HBM4E-002", "HBM4E", "Hiroshima", 91.2, 1190.0, 4e-12),
        ModuleReading("DDR5-104", "DDR5", "Taichung", 68.0, 640.0, 1e-14),
        ModuleReading("HBM4E-003", "HBM4E", "Boise", 85.0, 1250.0, 2e-12),
    ]
