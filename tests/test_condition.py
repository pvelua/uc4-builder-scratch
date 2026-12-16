from scratch import condition


def test_dry():
    assert condition(0) == "dry"


def test_muddy():
    assert condition(12) == "muddy"
