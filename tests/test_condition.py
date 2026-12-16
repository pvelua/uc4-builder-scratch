from scratch import condition


def test_dry():
    assert condition(0) == "dry"


def test_wet():
    assert condition(5) == "wet"


def test_muddy():
    assert condition(12) == "muddy"
