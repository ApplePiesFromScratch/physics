"""relmech: the library behind the book. Whole numbers and exact fractions only; every change is a transfer."""
from . import core, carry, mech, turn, pattern, network, field, share, evidence, fluid
from .core import Places, Refusal, SHORT, THETA, F, PLANTS


def planted(name, fn):
    """Run fn with the planted fault `name` switched on, and return what it returns: a check uses it to show it can fail."""
    core.PLANTS.add(name)
    try:
        return fn()
    finally:
        core.PLANTS.discard(name)
