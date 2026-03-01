from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List

import yaml


@dataclass
class ScannerConfig:
    default_ports: List[int]
    timeout_seconds: float
    max_workers: int
    delay_between_tasks_seconds: float


@dataclass
class DetectionConfig:
    brute_force_fail_threshold: int
    brute_force_window_seconds: int
    success_after_failures_min_failures: int


@dataclass
class AppConfig:
    scanner: ScannerConfig
    detections: DetectionConfig


def load_config(path: str | Path) -> AppConfig:
    p = Path(path)
    data: Dict[str, Any] = yaml.safe_load(p.read_text(encoding="utf-8")) or {}

    sc = data.get("scanner", {})
    det = data.get("detections", {})

    brute = det.get("brute_force", {})
    saf = det.get("success_after_failures", {})

    scanner = ScannerConfig(
        default_ports=list(sc.get("default_ports", [])),
        timeout_seconds=float(sc.get("timeout_seconds", 1.0)),
        max_workers=int(sc.get("max_workers", 100)),
        delay_between_tasks_seconds=float(sc.get("delay_between_tasks_seconds", 0.01)),
    )

    detections = DetectionConfig(
        brute_force_fail_threshold=int(brute.get("fail_threshold", 5)),
        brute_force_window_seconds=int(brute.get("window_seconds", 300)),
        success_after_failures_min_failures=int(saf.get("min_failures_before_success", 3)),
    )

    return AppConfig(scanner=scanner, detections=detections)
