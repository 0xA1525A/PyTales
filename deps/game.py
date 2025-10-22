# pytales/deps/game.py

"""
This is PyTales's custom-made game handler dependency.
"""

# Importing built-in modules.

import time as Time
import os as Os
import random as Random
import sys as Sys

from functools import lru_cache

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

@lru_cache(maxsize=None)
class Game:
    """
    This class contains everything related to the game's data.
    """

    class Info:
        """
        This class contains game's information.
        """

        game_title: str = "PyTales"
        version: str = "0.0.1"
        release: str = "In development"

        game_slogan: str = "A simply complex game of life."

        dev_title: str = "Quadlity"

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Ascii:
        """
        This class contains ascii arts.
        """

        game_title: str = open(f"{Sys.argv[0]}/ascii/game_title.txt", "r").read()[:-1]
        dev_title: str = open(f"{Sys.argv[0]}/ascii/dev_title.txt", "r").read()[:-1]

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Command:
        """
        This class contains game's command handlers and related variables.
        """

        prefix: str = "/"
        commands: list = ["help"]

        @classmethod
        def execute(cls, command: str) -> None:
            """
            This function executes command received from the input.
            """

            if command not in cls.commands:
                Io.Out.print_delayed(
                    "Command Execution Unit: ",
                    f"The command {command} is not recognisable."
                    f"Please use {cls.prefix}help to get list of all available commands.",
                    3
                )
                return

            match command:
                case "help":
                    Io.Out.print_delayed_newline(
                        "Help Centre:\n"
                        f"Welcome to {Game.Info.game_title} Help Centre."
                        "What kinda help you're looking for?",
                        3
                    )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Gameplay:
        """
        This class contains data of the on-going gameplay.
        This will be used to calculate in every game-round.
        """

        annaul_tax_percent: float = 10
        vat_percent: float = 7.0

        current_economy: int = 0.0
        on_going_events: list = []

        @classmethod
        def init(
            cls,
            *argv: list
        ) -> None:

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def pause(cls) -> None:
            """
            This function pauses the game, and require player to press enter to continue.
            """

            Io.Out.print_delayed("Press [enter] to continue.\\", 1)

            input()

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def end(
            cls,
            title: str,
            description: str 
        ) -> None:
            """
            This function ends the game with ending title message.
            """

            Io.Out.print_boxxed(
                f"{Io.Format.format(
                    ['Fg.yellow', 'Bg.red', 'bold', 'blink'],
                    ' Ending Achieved '
                )} {Io.Format.format('bold', title)}",
                description, 70, 1
            )

            exit()
            Os.system("exit")
            return

try:
    import deps.io as Io
    Io: object = Io.Io()
except Exception as e:
    print(
        "An error occured in deps/game.py while importing deps/io.py"
        f"\n{e}"
    ); exit()
