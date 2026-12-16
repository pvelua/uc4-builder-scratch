"""Trail condition helpers, small enough to change in one pull request."""


def condition(rain_mm: float) -> str:
    """Return the trail condition for the last 24 hours of rain."""
    if rain_mm >= 10:
        return "muddy"
    if rain_mm >= 2:
        return "wet"
    return "dry"
