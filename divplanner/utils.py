from __future__ import annotations

def parse_length_to_cm(s: str) -> float:
    """Converte string como '15m', '1500cm', '2.10m' para cm (float)."""
    s = s.strip().lower().replace(" ", "")
    if s.endswith("cm"):
        return float(s[:-2])
    if s.endswith("m"):
        return float(s[:-1].replace(",", ".")) * 100.0
    # se não tiver sufixo, assume cm
    return float(s.replace(",", "."))
