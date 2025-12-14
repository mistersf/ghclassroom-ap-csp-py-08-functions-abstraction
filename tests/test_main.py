from src.main import normalize_whitespace, make_display_name, make_username

def test_normalize_whitespace():
    assert normalize_whitespace("  a   b ") == "a b"
    assert normalize_whitespace("hello") == "hello"
    assert normalize_whitespace("   ") == ""

def test_make_display_name():
    assert make_display_name("  ada", "lovelace  ") == "Ada Lovelace"
    assert make_display_name("GRACE", "  hopper") == "Grace Hopper"

def test_make_username():
    assert make_username("Ada", "Lovelace", 2027) == "alovelace2027"
    assert make_username("  Grace", " Hopper  ", 2026) == "ghopper2026"
