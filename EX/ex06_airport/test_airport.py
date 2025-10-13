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
def test_flight_to_dest_basic():
    """Test."""
    assert airport.flights_to_destination(
        [
            "Tallinn,08:00,01h30m,OWL1234",
        ],
        "Tallinn",
    ) == ["08:00"]


def test_flight_to_dest_multiple():
    """Test."""
    assert airport.flights_to_destination(
        [
            "Tallinn,08:00,01h30m,OWL1234",
            "Tallinn,24:00,01h30m,OWL1234",
        ],
        "Tallinn",
    ) == ["08:00", "24:00"]


def test_flight_to_dest_multiple_similar():
    """Test."""
    assert airport.flights_to_destination(
        [
            "Tallinn,08:00,01h30m,OWL1234",
            "Helsinki,10:35,01h00m,BHM5678",
            "Tallinn,09:00,01h30m,OWL1235",
        ],
        "Tallinn",
    ) == ["08:00", "09:00"]


# flights schedule
def test_flights_schedule_basic():
    """Test."""
    assert airport.flights_schedule(
        [
            "Tallinn,08:00,01h30m,OWL1234",
        ]
    ) == {"08:00": ("Tallinn", "OWL1234")}


def test_flights_schedule_multiople():
    """Test."""
    assert airport.flights_schedule(
        [
            "Tallinn,08:00,01h30m,OWL1234",
            "Tallinn,09:00,01h30m,OWL1235",
        ]
    ) == {"08:00": ("Tallinn", "OWL1234"), "09:00": ("Tallinn", "OWL1235")}


def test_flights_schedule_multiple_similar():
    """Test."""
    assert airport.flights_schedule(
        [
            "Tallinn,08:00,01h30m,OWL1234",
            "Helsinki,10:35,01h00m,BHM5678",
            "Tallinn,09:00,01h30m,OWL1235",
        ]
    ) == {
        "08:00": ("Tallinn", "OWL1234"),
        "10:35": ("Helsinki", "BHM5678"),
        "09:00": ("Tallinn", "OWL1235"),
    }


# dest list
def test_dest_list_basic():
    """Test."""
    assert airport.destinations_list(
        {
            "08:00": ("Tallinn", "OWL1234"),
        }
    ) == ["Tallinn"]


def test_dest_list_multiople():
    """Test."""
    assert airport.destinations_list(
        {
            "08:00": ("Tallinn", "OWL1234"),
            "09:00": ("Tallinn", "OWL1235"),
        }
    ) == ["Tallinn"]


def test_dest_list_multiple_similar():
    """Test."""
    assert airport.destinations_list(
        {
            "08:00": ("Tallinn", "OWL1234"),
            "10:35": ("Helsinki", "BHM5678"),
            "09:00": ("Tallinn", "OWL1235"),
        }
    ) == [
        "Helsinki",
        "Tallinn",
    ]


# airline operating
def test_airline_operating_basic():
    assert airport.airlines_operating_today(
        {
            "08:00": ("Tallinn", "OWL1234"),
            "09:00": ("Tallinn", "OWL1235"),
        },
        {"OWL": "Owlbear Airlines", "BHM": "Beholder's Majesty Airlines"},
    ) == {"Owlbear Airlines"}


def test_airline_operating_multiple():
    assert airport.airlines_operating_today(
        {
            "08:00": ("Tallinn", "OWL1234"),
            "10:35": ("Helsinki", "BHM5678"),
            "09:00": ("Tallinn", "OWL1235"),
        },
        {"OWL": "Owlbear Airlines", "BHM": "Beholder's Majesty Airlines"},
    ) == {"Owlbear Airlines", "Beholder's Majesty Airlines"}


# dest by airline
def test_dest_by_airline_basic():
    assert airport.destinations_by_airline(
        {
            "08:00": ("Tallinn", "OWL1234"),
        },
        {"OWL": "Owlbear Airlines", "BHM": "Beholder's Majesty Airlines"},
    ) == {"Owlbear Airlines": {"Tallinn"}}

    assert airport.destinations_by_airline(
        {
            "08:00": ("Tallinn", "OWL1234"),
            "09:00": ("Tallinn", "OWL1235"),
        },
        {"OWL": "Owlbear Airlines", "BHM": "Beholder's Majesty Airlines"},
    ) == {"Owlbear Airlines": {"Tallinn"}}


def test_dest_by_airline_multiple():
    assert airport.destinations_by_airline(
        {
            "08:00": ("Tallinn", "OWL1234"),
            "10:35": ("Helsinki", "BHM5678"),
            "09:00": ("Tallinn", "OWL1235"),
        },
        {"OWL": "Owlbear Airlines", "BHM": "Beholder's Majesty Airlines"},
    ) == {"Owlbear Airlines": {"Tallinn"}, "Beholder's Majesty Airlines": {"Helsinki"}}

    assert airport.destinations_by_airline(
        {
            "08:00": ("Helsinki", "OWL1234"),
            "10:35": ("Helsinki", "BHM5678"),
            "09:00": ("Tallinn", "OWL1235"),
        },
        {"OWL": "Owlbear Airlines", "BHM": "Beholder's Majesty Airlines"},
    ) == {
        "Owlbear Airlines": {"Tallinn", "Helsinki"},
        "Beholder's Majesty Airlines": {"Helsinki"},
    }
