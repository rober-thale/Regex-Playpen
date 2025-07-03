from src.regex_playpen.explain import explain

def test_explain_digits():
    parts = explain(r"\d+")
    assert 'digit' in parts and any('quantifier' in p for p in parts)
