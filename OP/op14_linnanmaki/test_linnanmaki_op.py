"""Tests linnanmaki."""

import linnanmaki
import pytest


@pytest.fixture
def make_park():
    """Test fix."""
    return linnanmaki.LinnanMaki([])


@pytest.fixture
def ride(make_park: linnanmaki.LinnanMaki):
    """Test fix."""
    return linnanmaki.Ride(linnanmaki.RideType.RAKETTI, 2, 5, 120, make_park)


@pytest.fixture
def visitor():
    """Test fix."""
    return linnanmaki.Visitor("Alice", 25, 100, 150)


@pytest.fixture
def ticket(ride: linnanmaki.Ride):
    """Test fix."""
    return linnanmaki.Ticket(ride, 20)


@pytest.fixture
def ticket_1(ride: linnanmaki.Ride):
    """Test fix."""
    return linnanmaki.Ticket(ride, 10)


@pytest.fixture
def prem_ticket(ride: linnanmaki.Ride):
    """Test fix."""
    return linnanmaki.PremiumTicket(ride, 50)


@pytest.fixture
def visitor_1():
    """Test fix."""
    return linnanmaki.Visitor("Bob", 30, 100, 150)


@pytest.fixture
def visitor_2():
    """Test fix."""
    return linnanmaki.Visitor("Charlie", 10, 100, 100)


@pytest.fixture
def add_ride_1(make_park: linnanmaki.LinnanMaki):
    """Test fix."""
    return linnanmaki.Ride(
        linnanmaki.RideType.VIIKINKILAIVA, 120, 5, 100, make_park
    )  # lemmik lapsena


@pytest.fixture
def add_ride_2(make_park: linnanmaki.LinnanMaki):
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

    def test_assign_ride(
        self, add_ride_1: linnanmaki.Ride, add_employee_2: linnanmaki.Employee
    ):
        """Test."""
        assert add_employee_2.get_assigned_rides() == []
        add_employee_2.assign_ride(add_ride_1)
        assert len(add_employee_2.get_assigned_rides()) == 1

    def test_get_name(self, add_employee_3: linnanmaki.Employee):
        """Test."""
        assert add_employee_3.get_name() == "Cleaner"

    def test_get_role(self, add_employee_3: linnanmaki.Employee):
        """Test."""
        assert add_employee_3.get_role() == linnanmaki.EmployeeRole.CLEANER

    def test_str(
        self, add_employee_3: linnanmaki.Employee, add_employee_1: linnanmaki.Employee
    ):
        """Test."""
        assert str(add_employee_3) == "Cleaner (EmployeeRole.CLEANER)"
        assert str(add_employee_1) == "John Doe (EmployeeRole.MANAGER)"


class TestRide:
    """Test."""

    def test_add_rider(
        self,
        visitor: linnanmaki.Visitor,
        ticket: linnanmaki.Ticket,
        ride: linnanmaki.Ride,
    ):
        """Test."""
        visitor.buy_ticket(ticket)
        ride.add_rider(visitor, ticket)
        assert ride.get_current_riders() == {visitor: ticket}

    def test_add_multiple_rider(
        self,
        visitor: linnanmaki.Visitor,
        visitor_1: linnanmaki.Visitor,
        ticket: linnanmaki.Ticket,
        ticket_1: linnanmaki.Ticket,
        ride: linnanmaki.Ride,
    ):
        """Test."""
        visitor.buy_ticket(ticket)
        visitor_1.buy_ticket(ticket_1)
        ride.add_rider(visitor, ticket)
        ride.add_rider(visitor_1, ticket_1)
        assert ride.get_current_riders() == {}
        assert visitor.get_ticket_history() == [ticket]
        assert visitor_1.get_ticket_history() == [ticket_1]

    def test_start_and_finish_ride(
        self,
        visitor: linnanmaki.Visitor,
        ticket: linnanmaki.Ticket,
        ride: linnanmaki.Ride,
    ):
        """Test."""
        visitor.buy_ticket(ticket)
        assert ride.add_rider(visitor, ticket) is True
        ride.start_and_finish_ride()
        assert visitor.get_ticket_history() == [ticket]

    def test_add_rider_closed_prem(
        self,
        visitor_2: linnanmaki.Visitor,
        prem_ticket: linnanmaki.PremiumTicket,
        ride: linnanmaki.Ride,
    ):
        """Test."""
        visitor_2.buy_ticket(prem_ticket)
        assert ride.add_rider(visitor_2, prem_ticket) is True
        ride.start_and_finish_ride()

        assert ride.add_rider(visitor_2, prem_ticket) is True
        ride.start_and_finish_ride()

        assert ride.add_rider(visitor_2, prem_ticket) is True
        ride.start_and_finish_ride()

        assert ride.add_rider(visitor_2, prem_ticket) is False
        assert ride.start_and_finish_ride() is False

    def test_repair_manager(
        self,
        ride: linnanmaki.Ride,
        add_employee_1: linnanmaki.Employee,
        visitor_2: linnanmaki.Visitor,
        prem_ticket: linnanmaki.PremiumTicket,
    ):
        """Test."""
        visitor_2.buy_ticket(prem_ticket)
        assert ride.add_rider(visitor_2, prem_ticket) is True
        ride.start_and_finish_ride()

        assert ride.repair(add_employee_1) is True

    def test_repair_ride_op(
        self,
        ride: linnanmaki.Ride,
        add_employee_2: linnanmaki.Employee,
        visitor_2: linnanmaki.Visitor,
        prem_ticket: linnanmaki.PremiumTicket,
    ):
        """Test."""
        assert ride.repair(add_employee_2) is False

        add_employee_2.assign_ride(ride)

        visitor_2.buy_ticket(prem_ticket)
        assert ride.add_rider(visitor_2, prem_ticket) is True
        ride.start_and_finish_ride()

        assert ride.repair(add_employee_2) is True

    def test_repair_cleaner(
        self,
        ride: linnanmaki.Ride,
        add_employee_3: linnanmaki.Employee,
        visitor_2: linnanmaki.Visitor,
        prem_ticket: linnanmaki.PremiumTicket,
    ):
        """Test."""
        assert ride.repair(add_employee_3) is False

        add_employee_3.assign_ride(ride)

        visitor_2.buy_ticket(prem_ticket)
        assert ride.add_rider(visitor_2, prem_ticket) is True
        ride.start_and_finish_ride()

        assert ride.repair(add_employee_3) is False


class TestLinnanmaki:
    """Test."""

    def test_add_employee(
        self,
        add_employee_1: linnanmaki.Employee,
        add_employee_2: linnanmaki.Employee,
        add_employee_3: linnanmaki.Employee,
    ):
        """Test."""
        park = linnanmaki.LinnanMaki([])
        park.add_employee(add_employee_1)
        park.add_employee(add_employee_2)
        park.add_employee(add_employee_3)
        assert add_employee_1 in park.get_employees()
        assert add_employee_2 in park.get_employees()
        assert add_employee_3 in park.get_employees()


class TestTicket:
    """Test."""

    def test_create_ticket(self, ride: linnanmaki.Ride, ticket: linnanmaki.Ticket):
        """Test."""
        created = ticket.create_ticket(ride, linnanmaki.Ticket)
        assert isinstance(created, linnanmaki.Ticket)
        assert created.get_ride() == ride
        assert created.get_price() == 20

    def test_create_prem_ticket(
        self, ride: linnanmaki.Ride, prem_ticket: linnanmaki.PremiumTicket
    ):
        """Test."""
        created = prem_ticket.create_ticket(ride, linnanmaki.PremiumTicket)
        assert isinstance(created, linnanmaki.PremiumTicket)
        assert created.get_ride() == ride
        assert created.get_price() == 40

    def test_create_ticket_error(
        self,
        ride: linnanmaki.Ride,
        add_employee_1: linnanmaki.Employee,
        prem_ticket: linnanmaki.PremiumTicket,
    ):
        """Test."""
        with pytest.raises(ValueError):
            prem_ticket.create_ticket(ride, add_employee_1)


class TestVisitor:
    """Test."""

    def test_tickets_sorted_prem(self, ticket, prem_ticket, visitor):
        """Test."""
        visitor.buy_ticket(ticket)
        visitor.buy_ticket(prem_ticket)
        visitor.add_ticket_to_history(prem_ticket)
        visitor.add_ticket_to_history(ticket)
        assert visitor.tickets_sorted() == [prem_ticket, ticket]

    def test_tickets_sorted_price(self, ticket, visitor):
        """Test."""
        cheap = linnanmaki.Ticket(ticket.get_ride(), 10)
        rich = linnanmaki.Ticket(ticket.get_ride(), 30)
        visitor.buy_ticket(cheap)
        visitor.buy_ticket(rich)
        visitor.add_ticket_to_history(cheap)
        visitor.add_ticket_to_history(rich)
        assert visitor.tickets_sorted() == [rich, cheap]

    def test_tickets_sorted_duration(self, ticket, visitor):
        """Test."""
        long = linnanmaki.Ride(
            linnanmaki.RideType.HELIKOPTERI,
            2,
            10,
            ticket.get_ride().get_height_requirement(),
            ticket.get_ride().get_linnanmaki(),
        )
        short = linnanmaki.Ticket(ticket.get_ride(), 20)
        long = linnanmaki.Ticket(long, 20)
        visitor.buy_ticket(short)
        visitor.buy_ticket(long)
        visitor.add_ticket_to_history(short)
        visitor.add_ticket_to_history(long)
        assert visitor.tickets_sorted() == [long, short]

    def test_tickets_sorted_alphabetically(self, ticket, visitor):
        """Test."""
        a = linnanmaki.Ride(
            linnanmaki.RideType.HELIKOPTERI,
            2,
            ticket.get_ride().get_ride_duration(),
            ticket.get_ride().get_height_requirement(),
            ticket.get_ride().get_linnanmaki(),
        )
        b = linnanmaki.Ride(
            linnanmaki.RideType.RAKETTI,
            2,
            ticket.get_ride().get_ride_duration(),
            ticket.get_ride().get_height_requirement(),
            ticket.get_ride().get_linnanmaki(),
        )
        ta = linnanmaki.Ticket(a, 20)
        tb = linnanmaki.Ticket(b, 20)
        visitor.buy_ticket(ta)
        visitor.buy_ticket(tb)
        visitor.add_ticket_to_history(ta)
        visitor.add_ticket_to_history(tb)
        assert visitor.tickets_sorted() == [ta, tb]

    def test_tickets_sorted(self, ticket, prem_ticket):
        """Test."""
        op_visitor = linnanmaki.Visitor("op", 35, 2000, 180)

        a = linnanmaki.Ride(
            linnanmaki.RideType.HELIKOPTERI,
            2,
            1,
            ticket.get_ride().get_height_requirement(),
            ticket.get_ride().get_linnanmaki(),
        )
        b = linnanmaki.Ride(
            linnanmaki.RideType.MUKSUPUKSU,
            2,
            1,
            ticket.get_ride().get_height_requirement(),
            ticket.get_ride().get_linnanmaki(),
        )
        ta = linnanmaki.Ticket(a, 20)
        tb = linnanmaki.Ticket(b, 20)
        op_visitor.buy_ticket(ta)
        op_visitor.buy_ticket(tb)
        op_visitor.add_ticket_to_history(ta)
        op_visitor.add_ticket_to_history(tb)

        short_ride = linnanmaki.Ride(
            linnanmaki.RideType.VIIKINKILAIVA,
            2,
            900,
            ticket.get_ride().get_height_requirement(),
            ticket.get_ride().get_linnanmaki(),
        )
        long_ride = linnanmaki.Ride(
            linnanmaki.RideType.VIIKINKILAIVA,
            2,
            1000,
            ticket.get_ride().get_height_requirement(),
            ticket.get_ride().get_linnanmaki(),
        )
        short = linnanmaki.Ticket(short_ride, 20)
        long = linnanmaki.Ticket(long_ride, 20)
        op_visitor.buy_ticket(short)
        op_visitor.buy_ticket(long)
        op_visitor.add_ticket_to_history(short)
        op_visitor.add_ticket_to_history(long)

        cheap = linnanmaki.Ticket(ticket.get_ride(), 25)
        rich = linnanmaki.Ticket(ticket.get_ride(), 30)
        op_visitor.buy_ticket(cheap)
        op_visitor.buy_ticket(rich)
        op_visitor.add_ticket_to_history(cheap)
        op_visitor.add_ticket_to_history(rich)

        op_visitor.buy_ticket(prem_ticket)
        op_visitor.add_ticket_to_history(prem_ticket)

        assert op_visitor.tickets_sorted() == [
            prem_ticket,
            rich,
            cheap,
            long,
            short,
            ta,
            tb,
        ]
