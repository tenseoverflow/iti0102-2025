"""Tests for linnanmäki."""

import linnanmaki
from pytest import fixture


@fixture
def make_park():
    """Test fix."""
    return linnanmaki.LinnanMaki([])


def test_add_rider():
    """Test."""
