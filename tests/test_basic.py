from src.regex_playpen.cli import run

def test_simple_digit():
    out = run(r'\d+', 'a12b', '')
    assert out and out[0]['match'] == '12'
