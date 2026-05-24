import json
from dataclasses import dataclass
from typing import Dict, Any, List


@dataclass
class BitDropResult:
    collapsed: bytes
    meta: Dict[str, Any]


class BitDropEngine:
    def __init__(self, rule_file: str):
        with open(rule_file, "r") as f:
            self.rules = json.load(f)

        self.patterns = self.rules["patterns"]
        self.tags = self.rules["tags"]

    def compress(self, data: bytes) -> BitDropResult:
        out = bytearray()
        meta = {"version": self.rules["version"], "count": 0}

        i = 0
        n = len(data)

        while i < n:
            matched = False

            for pat in self.patterns:
                p = bytes.fromhex(pat["pattern"])
                tag = pat["tag"]

                if data.startswith(p, i):
                    out.append(self.tags[tag])
                    meta["count"] += 1
                    i += len(p)
                    matched = True
                    break

            if not matched:
                out.append(data[i])
                i += 1

        return BitDropResult(bytes(out), meta)

    def decompress(self, result: BitDropResult) -> bytes:
        out = bytearray()
        rev = {v: k for k, v in self.tags.items()}
        patterns = {p["tag"]: bytes.fromhex(p["pattern"]) for p in self.patterns}

        for b in result.collapsed:
            if b in rev:
                tag = rev[b]
                out.extend(patterns[tag])
            else:
                out.append(b)

        return bytes(out)
