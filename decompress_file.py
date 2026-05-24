from bitdrop.collapse_engine import BitDropEngine
import sys

engine = BitDropEngine("rules/v5_rules.json")

with open(sys.argv[1], "rb") as f:
    collapsed = f.read()

res = engine.decompress(
    type("R", (), {"collapsed": collapsed, "meta": {"version": 5}})
)

with open(sys.argv[1] + ".raw", "wb") as f:
    f.write(res)
