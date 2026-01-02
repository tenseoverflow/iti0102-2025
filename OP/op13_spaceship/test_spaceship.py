"""Tests spaceship."""

import pytest
import spaceship


@pytest.fixture
def add_spaceship():
    return spaceship.OPSpaceship("easy")


@pytest.fixture
def add_spaceship_hard():
    return spaceship.OPSpaceship("hard")


@pytest.fixture
def add_crewmate_red():
    return spaceship.Crewmate("Red")


@pytest.fixture
def add_guardian():
    return spaceship.GuardianAngel("Yellow", tasks=5)


@pytest.fixture
def add_altruist():
    return spaceship.Altruist("green")


@pytest.fixture
def add_sheriff():
    return spaceship.Sheriff("BLUE", tasks=0)


@pytest.fixture
def add_impostor_orange():
    return spaceship.Impostor("orANge")


@pytest.fixture
def add_impostor_black():
    return spaceship.Impostor("black")


@pytest.fixture
def add_impostor_purple():
    return spaceship.Impostor("Purple")


def the_whole_shabang(add_spaceship, *args):
    """Test."""
    for i in args:
        add_spaceship.add_crewmate(i)

    add_spaceship.start_game()


def test_add_crewmates_and_impostors_getters(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_guardian: spaceship.GuardianAngel,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_orange: spaceship.Impostor,
    add_impostor_black: spaceship.Impostor,
    add_impostor_purple: spaceship.Impostor,
):
    """Test."""
    assert add_spaceship.add_crewmate(add_crewmate_red) is True
    assert add_spaceship.add_crewmate(add_guardian) is True
    assert add_spaceship.add_crewmate(add_altruist) is True
    assert add_spaceship.add_crewmate(add_sheriff) is True
    assert add_spaceship.add_crewmate(spaceship.Crewmate("Red")) is False
    assert add_spaceship.add_crewmate(add_impostor_orange) is True
    assert add_spaceship.add_crewmate(add_impostor_black) is True
    assert add_spaceship.add_crewmate(add_impostor_purple) is True
    assert add_spaceship.add_crewmate(spaceship.Impostor("Pink")) is False

    assert add_spaceship.get_role_of_player(add_crewmate_red) == "Crewmate"
    assert add_spaceship.get_role_of_player(add_sheriff) == "Sheriff"
    assert add_spaceship.get_role_of_player(add_guardian) == "Guardian Angel"

    assert add_spaceship.get_crewmate_list() == sorted(
        [
            add_crewmate_red,
            add_guardian,
            add_altruist,
            add_sheriff,
        ],
        key=lambda x: x.get_color(),
    )

    assert add_spaceship.get_regular_crewmates() == [add_crewmate_red]

    assert add_impostor_orange.complete_task() is False

    assert add_crewmate_red.get_color() == "Red"
    assert add_impostor_black.get_color() == "Black"

    assert add_crewmate_red.get_found() is False
    add_crewmate_red.set_found()
    assert add_crewmate_red.get_found() is True

    assert str(add_crewmate_red) == "Crewmate Red, tasks left: 10."
    assert str(add_guardian) == "Guardian Angel Yellow, tasks left: 5."
    assert str(add_impostor_purple) == "Impostor Purple, kills: 0."

    assert add_spaceship.get_difficulty() == "easy"


def test_kill_protect_revive(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_guardian: spaceship.GuardianAngel,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_orange: spaceship.Impostor,
    add_impostor_purple: spaceship.Impostor,
):
    """Test."""
    the_whole_shabang(
        add_spaceship,
        add_crewmate_red,
        add_guardian,
        add_altruist,
        add_sheriff,
        add_impostor_orange,
        add_impostor_purple,
    )

    assert (
        add_spaceship.kill_crewmate(add_impostor_orange, add_guardian)
        == "Yellow was killed."
    )
    assert str(add_impostor_orange) == "Impostor Orange, kills: 1."
    assert add_guardian.is_alive() is False

    assert add_spaceship.protect_crewmate(add_guardian, add_altruist) is True
    assert add_altruist.is_protected() is True

    assert (
        add_spaceship.kill_crewmate(add_impostor_orange, add_altruist)
        == "Failed to kill Green."
    )

    assert add_spaceship.protect_crewmate(add_guardian, add_sheriff) is True
    assert add_sheriff.is_protected() is True
    assert add_altruist.is_protected() is False

    assert (
        add_spaceship.kill_impostor(add_sheriff, add_impostor_purple)
        == "Impostor Purple was killed."
    )
    assert add_impostor_purple.is_alive() is False

    assert add_spaceship.protect_crewmate(add_guardian, add_impostor_purple) is False
    assert add_sheriff.is_protected() is True

    assert add_spaceship.revive_crewmate(add_altruist, add_impostor_purple) is True
    assert add_impostor_purple.is_alive() is True

    assert add_spaceship.revive_crewmate(add_altruist, add_crewmate_red) is False

    assert (
        add_spaceship.kill_crewmate(add_impostor_purple, add_crewmate_red)
        == "Impostors won."
    )


def test_impostor_kills_sorting(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_orange: spaceship.Impostor,
    add_impostor_black: spaceship.Impostor,
    add_guardian: spaceship.GuardianAngel,
):
    """Test."""
    crewmate_1 = spaceship.Crewmate("White")
    crewmate_2 = spaceship.Crewmate("Pink")
    crewmate_3 = spaceship.Crewmate("Cyan")

    the_whole_shabang(
        add_spaceship,
        add_crewmate_red,
        add_altruist,
        add_sheriff,
        add_guardian,
        add_impostor_orange,
        add_impostor_black,
        crewmate_1,
        crewmate_2,
        crewmate_3,
    )

    assert (
        add_spaceship.kill_crewmate(add_impostor_orange, add_crewmate_red)
        == "Red was killed."
    )
    assert (
        add_spaceship.kill_crewmate(add_impostor_orange, add_sheriff)
        == "Blue was killed."
    )

    assert (
        add_spaceship.kill_crewmate(add_impostor_orange, add_altruist)
        == "Green was killed."
    )

    assert add_spaceship.get_impostor_with_most_kills() is add_impostor_orange

    ordered = add_spaceship.sort_impostors_by_kills()
    assert ordered[0] is add_impostor_orange
    assert ordered[1] is add_impostor_black

    assert add_spaceship.get_dead_players() == [
        add_crewmate_red,
        add_altruist,
        add_sheriff,
    ]


def test_tasks(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_guardian: spaceship.GuardianAngel,
    add_impostor_black: spaceship.Impostor,
):
    """Test."""
    add_spaceship.add_crewmate(add_crewmate_red)
    add_spaceship.add_crewmate(add_guardian)
    add_spaceship.add_crewmate(add_impostor_black)

    assert add_spaceship.complete_task(add_crewmate_red) is False

    add_spaceship.start_game()

    assert add_spaceship.complete_task(add_crewmate_red) is True

    assert add_spaceship.complete_task(add_impostor_black) is False

    assert add_spaceship.complete_task(add_guardian) is True
    assert add_spaceship.complete_task(add_guardian) is True
    assert add_spaceship.complete_task(add_guardian) is True
    assert add_spaceship.complete_task(add_guardian) is True
    assert add_spaceship.complete_task(add_guardian) is True
    assert add_spaceship.complete_task(add_guardian) is False
    assert add_spaceship.get_crewmate_with_least_tasks_remaining() == add_guardian

    sorted_crews = add_spaceship.sort_crewmates_by_remaining_tasks()
    assert sorted_crews[0] is add_guardian
    assert sorted_crews[1] is add_crewmate_red


def test_before_game(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_guardian: spaceship.GuardianAngel,
    add_altruist: spaceship.Altruist,
    add_impostor_black: spaceship.Impostor,
    add_sheriff: spaceship.Sheriff,
):
    """Test."""
    add_spaceship.add_crewmate(add_crewmate_red)
    add_spaceship.add_crewmate(add_guardian)
    add_spaceship.add_crewmate(add_altruist)
    add_spaceship.add_crewmate(add_sheriff)
    add_spaceship.add_crewmate(add_impostor_black)

    assert (
        add_spaceship.kill_impostor(add_sheriff, add_impostor_black)
        == "Failed to kill Black."
    )
    assert add_spaceship.revive_crewmate(add_altruist, add_guardian) is False
    assert add_spaceship.complete_task(add_crewmate_red) is False
    assert add_spaceship.protect_crewmate(add_guardian, add_crewmate_red) is False
    assert (
        add_spaceship.kill_crewmate(add_impostor_black, add_altruist)
        == "Failed to kill Green."
    )


def test_hard_game_impostors(
    add_spaceship_hard: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_guardian: spaceship.GuardianAngel,
    add_impostor_orange: spaceship.Impostor,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
):
    """Test."""
    the_whole_shabang(
        add_spaceship_hard,
        add_crewmate_red,
        add_guardian,
        add_altruist,
        add_sheriff,
        add_impostor_orange,
    )

    assert add_spaceship_hard.is_game_ongoing() is True

    assert (
        add_spaceship_hard.kill_crewmate(add_impostor_orange, add_crewmate_red)
        == "Red was killed."
    )

    assert add_spaceship_hard.report_dead_body(add_guardian, add_crewmate_red) is True

    assert add_spaceship_hard.cast_vote(add_crewmate_red, add_impostor_orange) is False

    assert add_spaceship_hard.is_meeting() is True

    assert add_spaceship_hard.end_meeting() == "No one was ejected. (Skipped)"

    assert add_spaceship_hard.is_meeting() is False

    assert (
        add_spaceship_hard.kill_crewmate(add_impostor_orange, add_sheriff)
        == "Blue was killed."
    )

    assert add_spaceship_hard.report_dead_body(add_altruist, add_sheriff) is True

    assert add_spaceship_hard.cast_vote(add_altruist, add_impostor_orange) is True
    assert add_spaceship_hard.cast_vote(add_guardian, add_altruist) is True

    assert add_spaceship_hard.get_votes() == {
        add_altruist: add_impostor_orange,
        add_guardian: add_altruist,
    }

    assert add_spaceship_hard.end_meeting() == "No one was ejected. (Tie)"

    assert (
        add_spaceship_hard.kill_crewmate(add_impostor_orange, add_guardian)
        == "Impostors won."
    )

    assert add_spaceship_hard.is_game_ongoing() is False


def test_hard_game_crewmates(
    add_spaceship_hard: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_guardian: spaceship.GuardianAngel,
    add_impostor_orange: spaceship.Impostor,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_black: spaceship.Impostor,
):
    """Test."""
    the_whole_shabang(
        add_spaceship_hard,
        add_crewmate_red,
        add_guardian,
        add_altruist,
        add_sheriff,
        add_impostor_orange,
        add_impostor_black,
    )

    assert add_spaceship_hard.is_game_ongoing() is True

    add_spaceship_hard.kill_crewmate(add_impostor_orange, add_crewmate_red)

    add_spaceship_hard.report_dead_body(add_guardian, add_crewmate_red)

    add_spaceship_hard.cast_vote(add_guardian, add_impostor_orange)
    add_spaceship_hard.cast_vote(add_altruist, add_impostor_orange)
    add_spaceship_hard.cast_vote(add_sheriff, add_impostor_orange)

    assert add_spaceship_hard.end_meeting() == "Orange was ejected."

    assert (
        add_spaceship_hard.kill_impostor(add_sheriff, add_impostor_black)
        == "Crewmates won."
    )

    assert add_spaceship_hard.is_game_ongoing() is False


def test_easy_game_crewmated(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_guardian: spaceship.GuardianAngel,
    add_impostor_orange: spaceship.Impostor,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_black: spaceship.Impostor,
):
    """Test."""
    the_whole_shabang(
        add_spaceship,
        add_crewmate_red,
        add_guardian,
        add_altruist,
        add_sheriff,
        add_impostor_orange,
        add_impostor_black,
    )

    assert add_spaceship.is_game_ongoing() is True

    add_spaceship.kill_crewmate(add_impostor_orange, add_crewmate_red)

    add_spaceship.report_dead_body(add_guardian, add_crewmate_red)

    add_spaceship.cast_vote(add_guardian, add_impostor_orange)
    add_spaceship.cast_vote(add_altruist, add_impostor_orange)
    add_spaceship.cast_vote(add_sheriff, add_impostor_orange)
    add_spaceship.cast_vote(add_impostor_black, add_impostor_orange)
    add_spaceship.cast_vote(add_impostor_orange, add_impostor_orange)

    assert add_spaceship.end_meeting() == "Orange was an Impostor. 1 Impostor remains."

    assert (
        add_spaceship.kill_impostor(add_sheriff, add_impostor_black) == "Crewmates won."
    )

    assert add_spaceship.is_game_ongoing() is False


def test_multiple_impostors_ejected(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_impostor_orange: spaceship.Impostor,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_black: spaceship.Impostor,
    add_impostor_purple: spaceship.Impostor,
    add_guardian: spaceship.GuardianAngel,
):
    """Test."""
    the_whole_shabang(
        add_spaceship,
        add_crewmate_red,
        add_altruist,
        add_sheriff,
        add_guardian,
        add_impostor_orange,
        add_impostor_black,
        add_impostor_purple,
    )

    assert add_spaceship.is_game_ongoing() is True

    add_spaceship.kill_crewmate(add_impostor_orange, add_crewmate_red)

    add_spaceship.report_dead_body(add_altruist, add_crewmate_red)

    add_spaceship.cast_vote(add_altruist, add_impostor_orange)
    add_spaceship.cast_vote(add_sheriff, add_impostor_orange)
    add_spaceship.cast_vote(add_impostor_black, add_impostor_orange)
    add_spaceship.cast_vote(add_impostor_orange, add_impostor_orange)
    add_spaceship.cast_vote(add_impostor_purple, add_impostor_orange)
    add_spaceship.cast_vote(add_guardian, add_impostor_orange)

    assert add_spaceship.end_meeting() == "Orange was an Impostor. 2 Impostors remain."


def test_one_impostor_ejected(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_impostor_orange: spaceship.Impostor,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_black: spaceship.Impostor,
    add_guardian: spaceship.GuardianAngel,
):
    """Test."""
    the_whole_shabang(
        add_spaceship,
        add_crewmate_red,
        add_altruist,
        add_sheriff,
        add_guardian,
        add_impostor_orange,
        add_impostor_black,
    )

    assert add_spaceship.is_game_ongoing() is True

    add_spaceship.kill_crewmate(add_impostor_orange, add_crewmate_red)

    add_spaceship.report_dead_body(add_altruist, add_crewmate_red)

    add_spaceship.cast_vote(add_altruist, add_impostor_orange)
    add_spaceship.cast_vote(add_sheriff, add_impostor_orange)
    add_spaceship.cast_vote(add_impostor_black, add_impostor_orange)
    add_spaceship.cast_vote(add_impostor_orange, add_impostor_orange)
    add_spaceship.cast_vote(add_guardian, add_impostor_orange)

    assert add_spaceship.end_meeting() == "Orange was an Impostor. 1 Impostor remains."


def test_multiple_impostors_crewmate_ejected(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_impostor_orange: spaceship.Impostor,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_black: spaceship.Impostor,
    add_guardian: spaceship.GuardianAngel,
):
    """Test."""
    crewmate_1 = spaceship.Crewmate("White")
    crewmate_2 = spaceship.Crewmate("Pink")
    add_spaceship.add_crewmate(crewmate_1)
    add_spaceship.add_crewmate(crewmate_2)
    the_whole_shabang(
        add_spaceship,
        add_crewmate_red,
        add_altruist,
        add_sheriff,
        add_guardian,
        add_impostor_orange,
        add_impostor_black,
    )

    assert add_spaceship.is_game_ongoing() is True

    add_spaceship.kill_crewmate(add_impostor_orange, add_crewmate_red)

    add_spaceship.report_dead_body(add_altruist, add_crewmate_red)

    add_spaceship.cast_vote(add_altruist, add_guardian)
    add_spaceship.cast_vote(add_sheriff, add_guardian)
    add_spaceship.cast_vote(add_impostor_black, add_guardian)
    add_spaceship.cast_vote(add_impostor_orange, add_guardian)
    add_spaceship.cast_vote(crewmate_1, add_guardian)
    add_spaceship.cast_vote(crewmate_2, add_guardian)
    add_spaceship.cast_vote(add_guardian, add_guardian)

    assert (
        add_spaceship.end_meeting() == "Yellow was not an Impostor. 2 Impostors remain."
    )


def test_one_impostor_crewmate_ejected(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_impostor_orange: spaceship.Impostor,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_guardian: spaceship.GuardianAngel,
):
    """Test."""
    the_whole_shabang(
        add_spaceship,
        add_crewmate_red,
        add_altruist,
        add_sheriff,
        add_guardian,
        add_impostor_orange,
    )

    assert add_spaceship.is_game_ongoing() is True

    add_spaceship.kill_crewmate(add_impostor_orange, add_crewmate_red)

    add_spaceship.report_dead_body(add_altruist, add_crewmate_red)

    add_spaceship.cast_vote(add_altruist, add_guardian)
    add_spaceship.cast_vote(add_sheriff, add_guardian)
    add_spaceship.cast_vote(add_impostor_orange, add_guardian)
    add_spaceship.cast_vote(add_guardian, add_guardian)

    assert (
        add_spaceship.end_meeting() == "Yellow was not an Impostor. 1 Impostor remains."
    )


def test_sheriff(
    add_spaceship: spaceship.OPSpaceship,
    add_crewmate_red: spaceship.Crewmate,
    add_impostor_orange: spaceship.Impostor,
    add_altruist: spaceship.Altruist,
    add_sheriff: spaceship.Sheriff,
    add_impostor_black: spaceship.Impostor,
):
    """Test."""
    the_whole_shabang(
        add_spaceship,
        add_crewmate_red,
        add_altruist,
        add_sheriff,
        add_impostor_orange,
        add_impostor_black,
    )
    assert (
        add_spaceship.kill_impostor(add_sheriff, add_impostor_black)
        == "Impostor Black was killed."
    )
    assert add_impostor_black.is_alive() is False

    assert (
        add_spaceship.kill_impostor(add_sheriff, add_crewmate_red)
        == f"Sheriff {add_sheriff.get_color()} guessed wrong."
    )
    assert add_sheriff.is_alive() is False
