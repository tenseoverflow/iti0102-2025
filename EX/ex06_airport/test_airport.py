"""Tests for airport.py."""

import airport


# dest and time
def test_dest_and_times_basic():
    """Test."""
    assert airport.destinations_and_times(
        [
            "Tallinn,08:00,01h30m,OWL1234",
        ]
    ) == {"Tallinn": ["08:00"]}


def test_dest_and_times_basic_multiple():
    """Test."""
    assert airport.destinations_and_times(
        [
            "Tallinn,08:00,01h30m,OWL1234",
            "Tallinn,24:00,01h30m,OWL1234",
        ]
    ) == {"Tallinn": ["08:00", "24:00"]}


def test_dest_and_times_empty():
    """Test."""
    assert airport.destinations_and_times([]) == {}


def test_dest_and_times_multiple():
    """Test."""
    assert airport.destinations_and_times(
        [
            "Tallinn,08:00,01h30m,OWL1234",
            "Helsinki,10:35,01h00m,BHM5678",
        ]
    ) == {"Tallinn": ["08:00"], "Helsinki": ["10:35"]}

    assert airport.destinations_and_times(
        [
            "Tallinn,12:00,01h30m,OWL1234",
            "Helsinki,10:35,01h00m,BHM5678",
            "Berlin,09:00,01h30m,OWL1235",
        ]
    ) == {"Tallinn": ["12:00"], "Helsinki": ["10:35"], "Berlin": ["09:00"]}


def test_dest_and_times_multiple_similar():
    """Test."""
    assert airport.destinations_and_times(
        [
            "Tallinn,08:00,01h30m,OWL1234",
            "Helsinki,10:35,01h00m,BHM5678",
            "Tallinn,09:00,01h30m,OWL1235",
        ]
    ) == {"Tallinn": ["08:00", "09:00"], "Helsinki": ["10:35"]}


def test_dest_and_times_spaces():
    """Test."""
    assert airport.destinations_and_times(
        [
            "  Tallinn,09:00 ,01h30m,OWL1234",
        ]
    ) == {"  Tallinn": ["09:00 "]}


# sort dict values
def test_sort_dict_values_basic_no_change():
    """Test."""
    assert airport.sort_dict_values({"Tallinn": ["10:00"]}) == {"Tallinn": ["10:00"]}


def test_sort_dict_values_basic():
    """Test."""
    assert airport.sort_dict_values({"Tallinn": ["10:00", "09:00"]}) == {
        "Tallinn": ["09:00", "10:00"]
    }


def test_sort_dict_values_multiple():
    """Test."""
    assert airport.sort_dict_values(
        {"Tallinn": ["10:00", "09:00"], "Helsinki": ["10:35"]}
    ) == {"Tallinn": ["09:00", "10:00"], "Helsinki": ["10:35"]}


# flight to dest
# def test_flight_to_dest_basic():
#     """Test."""
#     assert airport.flight_to_destination() == False


# flights schedule
# dest list
# airline operating
# dest by airline
