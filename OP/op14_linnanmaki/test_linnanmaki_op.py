"""Tests linnanmaki."""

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


@pytest.fixture
def add_employee_1():
    """Test employee 1."""
    return linnanmaki.Employee("John Doe", linnanmaki.EmployeeRole.MANAGER)


@pytest.fixture
def add_employee_2():
    """Test employee 2."""
    return linnanmaki.Employee("Jane Doe", linnanmaki.EmployeeRole.RIDE_OPERATOR)


@pytest.fixture
def add_employee_3():
    """Test employee 3."""
    return linnanmaki.Employee("Cleaner", linnanmaki.EmployeeRole.CLEANER)


class TestEmployee:
    """Test."""

    def test_assign_ride(self, add_ride_1, add_employee_1):
        """Test."""
        employee = add_employee_1
        assert employee.get_assigned_rides() == []
        employee.assign_ride(add_ride_1)
        assert employee.get_assigned_rides() == [add_ride_1]

    def test_get_name(self, add_employee_3):
        """Test."""
        employee = add_employee_3
        assert employee.get_name() == "Cleaner"

    def test_get_role(self, add_employee_3):
        """Test."""
        employee = add_employee_3
        assert employee.get_role() == linnanmaki.EmployeeRole.CLEANER
