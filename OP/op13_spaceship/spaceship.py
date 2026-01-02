"""Spaceship."""


class Crewmate:
    """Crewmate."""

    def __init__(self, color: str, tasks: int = 10):
        """Crewmate init."""
        self.color = color.lower().capitalize()
        self.tasks = tasks
        self.alive = True
        self.protected = False
        self.spaceship = None
        self.found = False

    def get_color(self):
        return self.color

    def is_alive(self):
        return self.alive

    def is_protected(self):
        return self.protected

    def __repr__(self):
        return f"{self.__class__.__name__} {self.color}, tasks left: {self.tasks}."

    def complete_task(self):
        if self.alive and self.tasks >= 1:
            self.tasks -= 1
            return True
        else:
            return False

    def get_found(self):
        """Found."""
        return self.found

    def set_found(self):
        """Found."""
        self.found = True


class Sheriff(Crewmate):
    """Sheriff."""

    def kill_impostor(self, crewmate: Crewmate):
        if self.alive and crewmate.spaceship is self.spaceship:
            if crewmate.__class__ == Impostor and crewmate.alive:
                if not crewmate.protected:
                    crewmate.alive = False
                    return True
                else:
                    crewmate.protected = False
                    return False
            else:
                if self.protected:
                    self.protected = False
                else:
                    self.alive = False
        return False


class GuardianAngel(Crewmate):
    """Guardian Angel."""

    def __repr__(self):
        return f"Guardian Angel {self.color}, tasks left: {self.tasks}."

    def __init__(self, color: str, tasks: int = 0):
        super().__init__(color, tasks)
        self.protected_crewmate = None

    def protect_crewmate(self, crewmate_to_protect: Crewmate):
        if (
            not self.alive
            and crewmate_to_protect.alive
            and not crewmate_to_protect.protected
            and crewmate_to_protect.spaceship is self.spaceship
        ):
            if self.protected_crewmate:
                self.protected_crewmate.protected = False
                self.protected_crewmate = crewmate_to_protect
                crewmate_to_protect.protected = True
            else:
                self.protected_crewmate = crewmate_to_protect
                crewmate_to_protect.protected = True
            return True
        else:
            return False


class Altruist(Crewmate):
    """Altruist."""

    def revive_crewmate(self, crewmate: Crewmate):
        if self.alive and not crewmate.alive and crewmate.spaceship is self.spaceship:
            crewmate.alive = True
            if not self.protected:
                self.alive = False

            return True
        else:
            return False


class Impostor(Crewmate):
    """Impostor"""

    def __init__(self, color: str, tasks: int = 0):
        super().__init__(color, tasks)
        self.kills = 0

    def kill_crewmate(self, crewmate: Crewmate):
        if (
            self.alive
            and crewmate.alive
            and crewmate.spaceship is self.spaceship
            and crewmate.__class__ != Impostor
        ):
            if not crewmate.protected:
                crewmate.alive = False
                self.kills += 1
                return True
            elif crewmate.protected:
                crewmate.protected = False

        return False

    def complete_task(self):
        return False

    def __repr__(self):
        return f"Impostor {self.color}, kills: {self.kills}."


class Spaceship:
    """Spaceship."""

    def __init__(self) -> None:
        self.crewmates: list = []

    def get_player_list(self):
        return [i for i in (self.crewmates)]

    def get_alive_players(self):
        return sorted(
            filter(lambda y: y.alive, self.get_player_list()),
            key=lambda x: (x.tasks, x.color),
        )

    def get_dead_players(self):
        return list(filter(lambda y: not y.alive, self.crewmates))

    def get_crewmate_list(self):
        return sorted(
            filter(lambda x: x.__class__ != Impostor, self.crewmates),
            key=lambda x: x.color,
        )

    def get_impostor_list(self):
        return sorted(
            filter(lambda x: x.__class__ == Impostor, self.crewmates),
            key=lambda y: y.color,
        )

    def add_crewmate(self, crewmate: Crewmate):
        if crewmate.color not in (i.color for i in self.crewmates):
            if (
                crewmate.__class__ == Impostor
                and len(list(filter(lambda x: x.__class__ == Impostor, self.crewmates)))
                >= 3
            ):
                return False

            crewmate.spaceship = self  # pyright: ignore[reportAttributeAccessIssue]
            self.crewmates.append(crewmate)
            return True
        else:
            return False

    def sort_crewmates_by_remaining_tasks(self):
        return sorted(
            filter(lambda y: y.__class__ != Impostor, self.get_alive_players()),
            key=lambda x: x.tasks,
        )

    def sort_impostors_by_kills(self):
        return sorted(self.get_impostor_list(), key=lambda x: x.kills, reverse=True)

    def get_regular_crewmates(self):
        return list(filter(lambda x: x.__class__ == Crewmate, self.crewmates))

    def get_role_of_player(self, crewmate: Crewmate):
        if crewmate.__class__ == GuardianAngel:
            return "Guardian Angel"
        else:
            return str(crewmate.__class__.__name__)

    def get_crewmate_with_least_tasks_remaining(self):
        return min(self.crewmates, key=lambda x: x.tasks)

    def get_impostor_with_most_kills(self):
        return max(self.get_impostor_list(), key=lambda x: x.kills)


class OPSpaceship(Spaceship):
    """OPSpaceship."""

    def __init__(self, difficulty: str):
        """Spaceship init."""
        if difficulty.lower() in ("hard", "easy"):
            self.difficulty = difficulty
        super().__init__()
        self.meeting = False
        self.votes: dict[Crewmate, Crewmate] = {}
        self.game = False

    def add_crewmate(self, crewmate: Crewmate) -> bool:
        """Add crewmate."""
        if not self.game:
            return super().add_crewmate(crewmate)

        return False

    def kill_impostor(self, sheriff: Sheriff, crewmate: Crewmate) -> str:
        """Kill crewmate."""
        if not self.meeting and self.game:
            killed = sheriff.kill_impostor(crewmate)
            if killed:
                if i := self.is_game_ended():
                    return i

                return f"Impostor {crewmate.get_color()} was killed."
            else:
                if i := self.is_game_ended():
                    return i

                return f"Sheriff {sheriff.get_color()} guessed wrong."

        return f"Failed to kill {crewmate.get_color()}."

    def kill_crewmate(self, impostor: Impostor, crewmate: Crewmate) -> str:
        """Kill crewmate."""
        if not self.meeting and self.game:
            killed = impostor.kill_crewmate(crewmate)
            if killed:
                if i := self.is_game_ended():
                    return i

                return f"{crewmate.get_color()} was killed."
            else:
                if i := self.is_game_ended():
                    return i

        return f"Failed to kill {crewmate.get_color()}."

    def complete_task(self, crewmate: Crewmate) -> bool:
        """Complete task."""
        if not self.meeting and self.game:
            return True
        else:
            return False

    def revive_crewmate(self, altruist: Altruist, crewmate: Crewmate) -> bool:
        """Revive."""
        if self.game and not self.meeting:
            revive = altruist.revive_crewmate(crewmate)

            if revive:
                return True

        return False

    def protect_crewmate(self, angel: GuardianAngel, crewmate: Crewmate) -> bool:
        """Protect."""
        if self.game and not self.meeting:
            protected = angel.protect_crewmate(crewmate)

            if protected:
                return True

        return False

    def start_game(self) -> bool:
        """Start."""
        if (
            len(self.get_impostor_list()) >= 1
            and len(self.get_crewmate_list()) >= 2
            and len(self.get_crewmate_list()) > len(self.get_impostor_list())
        ):
            self.game = True
            return True

        return False

    def report_dead_body(self, reporting_player: Crewmate, dead_body: Crewmate) -> bool:
        """Report."""
        if (
            reporting_player.is_alive()
            and not dead_body.is_alive()
            and not dead_body.get_found()
        ):
            self.meeting = True
            dead_body.set_found()

            return True

        return False

    def cast_vote(self, player: Crewmate, vote: Crewmate) -> bool:
        """Cast."""
        if (
            self.meeting
            and player not in self.votes.keys()
            and player.is_alive()
            and vote.is_alive()
        ):
            self.votes.update({player: vote})
            return True

        return False

    def end_meeting(self):
        """Meeting."""
        counted: dict[Crewmate, int] = {}
        for i in self.votes.values():
            if i not in counted:
                counted.update({i: 1})

            counted[i] += 1

        if sum(counted.values()) == 0 or (
            len(self.get_alive_players()) - sum(counted.values())
        ) > max(counted.values()):
            return "No one was ejected. (Skipped)"

        maxxed = sorted(counted, key=lambda x: counted[x], reverse=True)
        if sum(counted.values()) == len(self.get_alive_players()) or (
            len(maxxed) > 1 and maxxed[0] == maxxed[1]
        ):
            return "No one was ejected. (Tie)"

        maxxed[0].set_found()
        maxxed[0].alive = False

        self.votes.clear()

        if ended := self.is_game_ended():
            return ended

        if self.difficulty == "easy":
            impostors_alive = len(
                list(filter(lambda x: x.is_alive(), self.get_impostor_list()))
            )
            if isinstance(maxxed[0], Impostor):
                if impostors_alive > 1:
                    return f"{maxxed[0].get_color()} was an Impostor. {impostors_alive} Impostors remain."
                else:
                    return f"{maxxed[0].get_color()} was an Impostor. {impostors_alive} Impostor remains."

            else:
                if impostors_alive > 1:
                    return f"{maxxed[0].get_color()} was not an Impostor. {impostors_alive} Impostors remain."
                else:
                    return f"{maxxed[0].get_color()} was not an Impostor. {impostors_alive} Impostor remains."
        else:
            return f"{maxxed[0]} was ejected."

    def is_game_ended(self):
        """Game."""
        if len(list(filter(lambda x: x.is_alive(), self.get_crewmate_list()))) <= len(
            list(filter(lambda x: x.is_alive(), self.get_impostor_list()))
        ):
            return "Impostors won."
        elif not len(list(filter(lambda x: x.is_alive(), self.get_impostor_list()))):
            return "Crewmates won."

    def get_votes(self):
        """Votes."""
        return self.votes

    def get_difficulty(self):
        """Digg."""
        return self.difficulty

    def is_game_ongoing(self):
        """Game."""
        return self.game

    def is_meeting(self):
        """Meeting."""
        return self.meeting


if __name__ == "__main__":
    print("Spaceship.")

    spaceship = Spaceship()
    print(spaceship.get_dead_players())  # -> []
    print()

    print("Let's add some crewmates.")
    red = Crewmate("Red")
    yellow = GuardianAngel("Yellow", tasks=5)
    white = Crewmate("WHITE")

    green = Altruist("green")

    blue = Sheriff("BLUE", tasks=0)

    print(red)  # -> Crewmate Red, tasks left: 10.
    print(yellow)  # -> Guardian Angel Yellow, tasks left: 5.
    print(blue)  # -> Sheriff Blue, tasks left: 0.

    print()

    print("Let's make Yellow complete a task.")
    yellow.complete_task()
    print(yellow)  # ->  Guardian Angel Yellow, tasks left: 4.
    print()

    print("Adding crewmates to Spaceship:")
    spaceship.add_crewmate(red)
    spaceship.add_crewmate(yellow)
    spaceship.add_crewmate(green)
    spaceship.add_crewmate(blue)
    spaceship.add_crewmate(white)
    print(
        spaceship.get_player_list()
    )  # -> [Crewmate Red, tasks left: 10., Guardian Angel Yellow, tasks left: 4., Altruist Green, tasks left: 10., Sheriff Blue, tasks left: 0., Crewmate White, tasks left: 10.]
    print()

    print("Now let's add impostors.")
    orange = Impostor("orANge")
    black = Impostor("black")
    purple = Impostor("Purple")
    spaceship.add_crewmate(orange)
    spaceship.add_crewmate(black)

    print(
        spaceship.add_crewmate(Impostor("Blue"))
    )  # False (Blue player already exists in Spaceship.)
    print(spaceship.add_crewmate(purple))  # True
    print(
        spaceship.add_crewmate(Impostor("Pink"))
    )  # False (No more than three impostors can be on Spaceship.)
    print(
        spaceship.get_impostor_list()
    )  # -> [Impostor Orange, kills: 0., Impostor Black, kills: 0., Impostor Purple, kills: 0.]
    print()

    print("The game has begun! Orange goes for the kill.")
    orange.kill_crewmate(yellow)
    print(yellow.complete_task())  # -> False (Dead players cannot complete tasks.)
    print(orange)  # -> Impostor Orange, kills: 1.
    print(black.kill_crewmate(purple))  # -> False (You can't kill another Impostor)
    print(spaceship.get_dead_players())  # -> [Guardian Angel Yellow, tasks left: 4.]
    print()

    print("Yellow is a Guardian angel, and can protect their allies when dead.")
    yellow.protect_crewmate(green)
    print(
        orange.kill_crewmate(green)
    )  # -> False (Green is protected by a Guardian Angel)
    print(green.is_alive())  # -> True
    print(green.is_protected())  # -> False
    print()

    print("Green revives their ally.")
    purple.kill_crewmate(red)
    print(red.is_alive())  # -> False
    print(green.revive_crewmate(red))  # -> True
    print(red.is_alive())  # -> True
    print()

    print("Let's check if the sorting and filtering works correctly.")

    print(red.complete_task())  # -> True
    print(blue.complete_task())  # -> False (Blue has 0 tasks remaining.)
    print(
        spaceship.get_dead_players()
    )  # -> [Guardian Angel Yellow, tasks left: 4., Altruist Green, tasks left: 10.]
    print(spaceship.get_role_of_player(blue))  # -> Sheriff
    print(
        spaceship.sort_crewmates_by_remaining_tasks()
    )  # -> [Sheriff Blue, tasks left: 0., Crewmate Red, tasks left: 9., Crewmate White, tasks left: 10.]
    purple.kill_crewmate(blue)
    print(
        spaceship.sort_impostors_by_kills()
    )  # -> [Impostor Purple, kills: 2., Impostor Orange, kills: 1., Impostor Black, kills: 0.]
    print(
        spaceship.get_regular_crewmates()
    )  # -> [Crewmate Red, tasks left: 9., Crewmate White, tasks left: 10.]
    print()

    print(
        "Let's check that crewmates cannot interact with crewmates on other spaceships."
    )
    spaceship2 = Spaceship()
    red2 = Crewmate("Red")
    print(
        spaceship2.add_crewmate(red2)
    )  # True (Even if a red crewmate exists on another spaceship, this spaceship doesn't have one.)
    print(purple.kill_crewmate(red2))  # False (The crewmate is on another spaceship)
