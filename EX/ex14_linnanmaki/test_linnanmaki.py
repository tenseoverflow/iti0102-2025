"""Tests for linnanmäki."""

import linnanmaki
import pytest


@pytest.fixture
def make_park():
    """Test fix."""
    return linnanmaki.LinnanMaki([])


@pytest.fixture
def ride(make_park):
    """Test fix."""
    return linnanmaki.Ride(linnanmaki.RideType.RAKETTI, 2, 5, 120, make_park)


@pytest.fixture
def visitor():
    """Test fix."""
    return linnanmaki.Visitor("Alice", 25, 100, 150)


@pytest.fixture
def ticket(ride):
    """Test fix."""
    return linnanmaki.Ticket(ride, 20)


@pytest.fixture
def visitor_1():
    """Test fix."""
    return linnanmaki.Visitor("Bob", 30, 5, 150)


@pytest.fixture
def visitor_2():
    """Test fix."""
    return linnanmaki.Visitor("Charlie", 10, 100, 100)


@pytest.fixture
def add_ride_1(make_park):
    """Test fix."""
    return linnanmaki.Ride(
        linnanmaki.RideType.VIIKINKILAIVA, 120, 5, 100, make_park
    )  # lemmik lapsena


@pytest.fixture
def add_ride_2(make_park):
    """Test fix."""
    return linnanmaki.Ride(
        linnanmaki.RideType.HELIKOPTERI,
        80,
        5,
        80,
        make_park,
    )


class TestRide:
    """Test."""

    # Testing clear current riders
    def test_clear_riders(self, add_ride_1):
        """Test."""
        add_ride_1.clear_current_riders()
        assert len(add_ride_1.get_current_riders()) == 0

    # Testing get_linnanmaki
    def test_get_linnan(self, add_ride_1):
        """Test."""
        park = add_ride_1.get_linnanmaki()
        assert isinstance(park, linnanmaki.LinnanMaki)

    # Testing get height req
    def test_height_req(self, add_ride_1):
        """Test."""
        assert add_ride_1.get_height_requirement() == 100

    # Testing get ride
    def test_get_ride(self, add_ride_1):
        """Test."""
        assert add_ride_1.get_ride_name() == "VIIKINKILAIVA"

    # Testing get_ride_dur
    def test_get_ride_dur(self, add_ride_1):
        """Test."""
        assert add_ride_1.get_ride_duration() == 5

    # Testing str
    def test_str_ride(self, add_ride_1):
        """Test."""
        assert (
            str(add_ride_1)
            == "VIIKINKILAIVA (Viikinkilaiva) - Capacity: 120, Duration: 5 seconds"
        )


class TestLinnanmaki:
    """Test."""

    # Testing add_park_rider
    def test_add_rider(self, make_park, add_ride_1):
        """Test."""
        make_park.add_ride(add_ride_1)
        assert add_ride_1 in make_park._LinnanMaki__rides

    def test_add_rider_multiple(self, make_park, add_ride_1, add_ride_2):
        """Test."""
        park = make_park
        park.add_ride(add_ride_1)
        park.add_ride(add_ride_2)
        assert len(park._LinnanMaki__rides) == 2

    def test_add_rider_no(self, make_park):
        """Test."""
        park = make_park
        assert len(park._LinnanMaki__rides) == 0

    def test_add_rider_dup(self, make_park, add_ride_1, add_ride_2):
        """Test."""
        park = make_park
        park.add_ride(add_ride_1)
        park.add_ride(add_ride_2)
        assert len(park._LinnanMaki__rides) == 2

    # Testing get visitors
    def test_get_visitors(self, make_park, visitor, ticket):
        """Test."""
        park = make_park
        visitor._Visitor__ticket_history.append(ticket)
        park.add_visitor(visitor)
        visitors = list(park.get_visitors())
        assert visitor in visitors

    # Testing str
    def test_str_park(self, make_park, add_ride_1, add_ride_2):
        """Test."""
        park = make_park
        park.add_ride(add_ride_1)
        park.add_ride(add_ride_2)
        park_str = str(park)
        assert "Park with 2 rides and 0 visitors." in park_str


class TestVisitor:
    """Test."""

    def test_init(self, visitor):
        """Test."""
        assert visitor.get_name() == "Alice"
        assert visitor.get_age() == 25
        assert visitor.get_balance() == 100
        assert visitor.get_height() == 150

    def test_buy_ticket_success(self, visitor, ticket):
        """Test."""
        assert visitor.buy_ticket(ticket)
        assert visitor.get_balance() == 80
        assert ticket in visitor.get_tickets()

    def test_buy_ticket_fail_balance(self, ride, visitor_1):
        """Test."""
        ticket = linnanmaki.Ticket(ride, 20)
        visitor_1.buy_ticket(ticket)
        assert visitor_1.get_balance() == 5
        assert ticket not in visitor_1.get_tickets()

    def test_buy_ticket_fail_height(self, ride, visitor_2):
        """Test"""
        ticket = linnanmaki.Ticket(ride, 20)
        visitor_2.buy_ticket(ticket)
        assert visitor_2.get_balance() == 100
        assert ticket not in visitor_2.get_tickets()

    def test_len(self, visitor, ticket):
        """Test."""
        assert len(visitor) == 0
        visitor._Visitor__ticket_history.append(ticket)
        assert len(visitor) == 1

    def test_str(self, visitor):
        """Test."""
        assert str(visitor) == "Alice, Age: 25, Balance: €100"


class TestTicket:
    """Test."""

    def test_str(self, ride, ticket):
        """Test."""
        ticket_str = str(ticket)
        assert ticket_str.startswith("Ticket #")
        assert "for RAKETTI" in ticket_str
        assert ticket_str.endswith("(€20)")
