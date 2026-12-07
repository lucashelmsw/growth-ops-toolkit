from ad_name import parse, AdName

def test_roundtrip():
    s = "🟢 BOF: Comparison Closer: Internal: Creator A: Why people switch: Audience A: V"
    assert parse(s).build() == s

def test_hook_with_colon():
    s = "🔴 TOF: Prospecting: Affiliate: Creator B: Warning: read this first: Audience B: V"
    assert parse(s).hook == "Warning: read this first"

def test_color_stage_mismatch():
    try:
        parse("🟢 TOF: A: B: C: D: E: F")
    except ValueError:
        return
    raise AssertionError("expected ValueError")
