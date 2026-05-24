from bitdrop.collapse_engine import BitDropEngine
import sys

engine = BitDropEngine("rules/v5_rules.json")

with open(sys.argv[1], "rb") as f:
    data = f.read()

res = engine.compress(data)

with open(sys.argv[1] + ".bdrop", "wb") as f:
    f.write(res.collapsed)
