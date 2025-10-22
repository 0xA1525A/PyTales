#!/usr/bin/env python
# Note that this "Shebang" (#!...) is only work on linux-machines.
# If this line right here causes issues or execution problems.
# You can just comment the line, and everything will be working fine.

# This PyTales project is meant to be linux-compatible, because 1 of the dev uses ArchLinux.
# Whilst 1 another uses MacOS, and 2 dev uses Windows. So it's the best approach if we start-
# from exactly what we have, by developing on 1 main linux-machine. and allow everyone to-
# develop and manipulate the file using linux's server feature host-up the ssh connection.

# Copyright under the MIT License owned by QuadlityTeam since 2024. All rights reserved.  <(' )
""" # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# ░▒▓███████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░▒▓██████▓▒░░▒▓█▓▒░      ░▒▓████████▓▒░░▒▓███████▓▒░ #
# ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░      ░▒▓█▓▒░        #
# ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░      ░▒▓█▓▒░        #
# ░▒▓███████▓▒░ ░▒▓██████▓▒░   ░▒▓█▓▒░  ░▒▓████████▓▒░▒▓█▓▒░      ░▒▓██████▓▒░  ░▒▓██████▓▒░  #
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░             ░▒▓█▓▒░ #
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░             ░▒▓█▓▒░ #
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░▒▓████████▓▒░▒▓███████▓▒░  #
#                                                                                             #
# Pytales by QuadlityTeam - Computer Engineering @ Dhurakij Pundit University, Since 2024     #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # """

# TODO:
# Make and re-appropriatise the story-line.
# Finish the player's character generation algorithm.

# Setting up & Preparation section

from deps.const import *

try:
    if FLAG_BE_VERBOSE:
        print("Importing built-in modules...")

    import math as Math
    import random as Random
    import time as Time
    import os as Os
    import sys as Sys
    # import rich as Rich

    from functools import lru_cache
    from typing import *

    # Also for future consideration: might implement these custom-datatypes-
    # to improve project's memory efficiency.
    from numpy import (
        int8, int16, int32, int64, uint8, uint16, uint32, uint64,
        float16, float32, float64, complex64, complex128
    )
except Exception as e:
    print(
        "An error occured while importing built-in modules.\n"
        f"Error: {e}"
    ); exit()
else:
    if FLAG_BE_VERBOSE:
        print("Successfully imported built-in modules.")

try:
    if FLAG_BE_VERBOSE:
        print("Importing custom-made dependencies...")

    import deps.game as Game
    import deps.event as Event
    import deps.io as Io
    import deps.enum as Enum
    import deps.player as Player
    # import deps.npc as Npc
    # import deps.dialogue as Dialogue

    from deps.alias import *
except Exception as e:
    print(
        "An error occured while importing custom-made dependencies.\n"
        f"Error: {e}"
    ); exit()
else:
    if FLAG_BE_VERBOSE:
        print("Successfully imported custom-made dependencies.")

try:
    if FLAG_BE_VERBOSE:
        print("Creating custom-made dependencies' instances...")

    Game: object = Game.Game()
    Event: object = Event.Event()
    Io: object = Io.Io()
    Enum: object = Enum.Enum()
    Player: object = Player.Player()
    # Npc: object = Npc.Npc()
    # Dialogue: object = Dialogue.Dialogue()
except Exception as e:
    print(
        "An error occured while creating custom-made dependencies' instances.\n"
        f"Error: {e}"
    ); exit()
else:
    if FLAG_BE_VERBOSE:
        print("Successfully created custom-made dependencies' instances.")

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

@lru_cache(maxsize=None)
class PyTales:
    """
    Here is the main game class. The game begins here.
    """

    @classmethod
    def __init__(cls, argv: str) -> None:
        """
        Setting up everything, before the actual main game loop in PyTales.main() function-
        will be called.
        """

        argv: array[str|void] = argv.split("\\\\\\")

        if len(argv) > 0:
            pass

        if FLAG_STARTUP_INTRO:
            Event.game_initialised(20)

        while True:
            match Io.In.input_choice(
                "",
                "That's not a valid choice.",
                [
                    Io.Format.format(["Fg.light_cyan", "blink"], "Start"),
                    Io.Format.format("Fg.light_green", "Tutorial"),
                    Io.Format.format("Fg.yellow", "Credits"),
                    Io.Format.format("Fg.light_red", "Exit")
                ],
                0,
                1
            )["index"]:
                case 0:
                    if Io.In.input_limited(
                        "Are you sure?\\ This game might take a "
                        "\0looooooooooooooong\1 time to play.\n"
                        f"\\Please type \"{Io.Format.format('Fg.light_cyan', 'hello world')}\""
                        " to start the game.",
                        "That's not a valid answer.",
                        ["hello world", "nah"],
                        7.5
                    )["index"] == 0:
                        Io.Out.print_progress(
                            "Preparing",
                            Io.Format.format("Fg.green", "-"),
                            Io.Format.format("Fg.yellow", "C"),
                            " ",
                            3
                        )

                        Io.Out.clear()
                        break
                    pass
                case 1:
                    pass
                case 2:
                    Io.Out.print_boxxed(
                        f"{Io.Format.format(['Fg.yellow', 'bold'], 'Developer Credits')}",
                        "Hey! We're not expecting you to literally reading all these credits"
                        ". It's quite rare for someone to care about the dev. If you know"
                        " what we're talking about."
                        "\n\nBut anyways. Here are the credits you're asking for.\n\n"
                        f"Project: {Io.Format.format('Fg.light_green', Game.Info.game_title)}"
                        f"\nDeveloper: {Io.Format.format('Fg.yellow', Game.Info.dev_title)}\n"
                        "           Base/Fundamental: Natthakit Thawaichai\n"
                        "           Programming     : Sandeee   Makim\n"
                        "                             Poramet   Poksuk\n"
                        "                             Thunggoen Lakchai\n"
                        "           Story/Contents  : Pimmada   Chanwongsa\n"
                        "           Bug hunting     : Sandee    Makim\n"
                        "                             Thunggoen Lakchai\n"
                        "           Maintenances    : Natthakit Thawaichai\n",
                        70,
                        1
                    )
                    pass

                case 3:
                    Event.quit_before_start()

        if FLAG_INIT_MAIN:
            cls.main()

        return

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @classmethod
    def main(cls) -> void:
        """
        Here is the main game loop.
        Everything that is or/and able to occured in the game is started here.
        Enjoy debugging, Lads.
        - Ducklord, Your beloved nerd fucktard.
        """

        Io.Out.print_delayed(Io.Format.format(
            ["italic", "dim"],
            "June 21st 2024\\\\\n"
            "After a long rest of semester break. The university has opened.\n"
        ), 3)

        return

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

if __name__ == "__main__":
    if FLAG_WARN_TERM_WIDTH and Os.get_terminal_size().columns < MIN_TERM_WIDTH:
        print(f"Terminal too small. Must be at least {MIN_TERM_WIDTH} character wide.")
        while True:
            if Os.get_terminal_size().columns >= MIN_TERM_WIDTH:
                break

    Io.Out.print_progress(
        "Initialising PyTales",
        Io.Format.format('Fg.light_green', '-'),
        Io.Format.format('Fg.yellow', 'C'),
        " ",
        3
    )

    PyTales("\\\\\\".join(Sys.argv))
