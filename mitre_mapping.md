from __future__ import annotations

from dataclasses import dataclass
from typing import List, Dict


@dataclass(frozen=True)
class MitreTechnique:
    id: str
    name: str
    url: str


# Minimal set relevant to this project.
TECHNIQUES: Dict[str, MitreTechnique] = {
    "T1110": MitreTechnique("T1110", "Brute Force", "https://attack.mitre.org/techniques/T1110/"),
    "T1078": MitreTechnique("T1078", "Valid Accounts", "https://attack.mitre.org/techniques/T1078/"),
    "T1046": MitreTechnique("T1046", "Network Service Discovery", "https://attack.mitre.org/techniques/T1046/"),
}


def techniques(ids: List[str]) -> List[dict]:
    out: List[dict] = []
    for tid in ids:
        t = TECHNIQUES.get(tid)
        if t:
            out.append({"id": t.id, "name": t.name, "url": t.url})
        else:
            out.append({"id": tid, "name": "Unknown Technique", "url": ""})
    return out
