from bitdrop.collapse_engine import BitDropEngine

def test_roundtrip():
    engine = BitDropEngine("rules/v5_rules.json")
    data = b"hello world 00000000 FFFFFFFF"
    res = engine.compress(data)
    restored = engine.decompress(res)
    assert restored == data
