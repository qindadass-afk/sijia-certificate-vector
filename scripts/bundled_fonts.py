"""Resolve bundled fonts relative to this module, independent of the working directory."""
from pathlib import Path
from base64 import b64encode

ROOT = Path(__file__).resolve().parent.parent / "assets" / "fonts"
WEIGHTS = (400, 500, 600)

def font_path(weight):
    if weight not in WEIGHTS:
        raise ValueError("Expected 400, 500 or 600")
    p = ROOT / f"JiangChengYuanTi-{weight}W.ttf"
    if not p.is_file():
        raise FileNotFoundError(p)
    return p

def css(weights=WEIGHTS):
    rules = []
    for weight in weights:
        data = b64encode(font_path(weight).read_bytes()).decode("ascii")
        rules.append("@font-face{font-family:RDDYuan;font-style:normal;"
                     f"font-weight:{weight};src:url(data:font/ttf;base64,{data}) format('truetype');}}")
    return "\n".join(rules)

if __name__ == "__main__":
    for weight in WEIGHTS:
        print(weight, font_path(weight))
