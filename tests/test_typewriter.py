import pytest
from typewriter import Velocity, COLORS


def test_velocity_values():
    assert Velocity.NORMAL.value == 0
    assert Velocity.SLOW.value == 0.45
    assert Velocity.ULTRAFAST.value == 0.10


def test_colors_defined():
    assert len(COLORS) >= 2
