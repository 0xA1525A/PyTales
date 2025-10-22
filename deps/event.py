# pytales/deps/event.py

"""
This is PyTales's custom-made in-game event handler dependency.
"""

# Importing built-in modules.

import time as Time
import os as Os
import random as Random
import math as Math
import atexit as AtExit
import sys as Sys

from functools import lru_cache
from deps.const import *

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

@lru_cache(maxsize=None)
class Event:
    """
    This class contains all of event handler.
    """

    @classmethod
    def game_initialised(self, duration_sec: float) -> None:
        """
        This function will be called when the game file is being executed.
        """

        Io.Out.clear()
        Io.Out.print_delayed(
            Io.Format.format("Fg.yellow", Game.Ascii.dev_title),
            duration_sec * 0.4,
            False
        )
        
        Time.sleep(2)
        Io.Out.clear()

        Io.Out.print_delayed(
            f"{Io.Format.format(
                ['Bg.red', 'Fg.white', 'blink', 'bold'],
                ' ULTIMATELY IMPORTANT WARNING - THIS IS NOT A JOKE '
            )}\n"
            f"{Io.Format.format(
                ['Fg.light_red', 'bold'],
                '\\\nThis game is rated as an 18+ rate game\nIt contains tons of sensitive '
                'contents, such as flashing contents, hopelessness, self-harm, and death.\n'
                'If you\'re under the age of 18, or having mental difficulties, such as '
                'depression or epilepsy.\nWe\'re encouraging you to close the game, '
                'and find something else to do.\nYour life is inifinitely worth '
                'more than this game. Take care of yourself ;) - Quadlity.'
            )}",
            10
        )

        print()
        Game.Gameplay.pause()
        Io.Out.clear()

        Io.Out.print_delayed(
            f"{Io.Format.format('Fg.yellow', Game.Info.dev_title)} Present...",
            duration_sec * 0.05,
            False
        ); print()
        Io.Out.print_delayed(
            Io.Format.format("Fg.light_green", Game.Ascii.game_title),
            duration_sec * 0.4
        ); print()
        Io.Out.print_delayed(
            f"{Io.Format.format('Fg.light_green', Game.Info.game_title)}:"
            f"\\\2 {Game.Info.game_slogan}",
            duration_sec * 0.15
        ); print()

        Time.sleep(1)

        return

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @classmethod
    def quit_before_start(self) -> None:
        """
        This function will be called if the user quit immediately even before the game enter-
        the main execution loop.
        """

        Game.Gameplay.end(
            Io.Format.format('Fg.red', 'Absolute Coward'),
            "You literally fled the game before the game start... Fucking pathetic."
        )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
 
    @staticmethod
    @AtExit.register
    def exit_handler() -> None:
        """
        This function will be called immediately if the user quit the game.
        """

        if Sys.argv[0] != "" and FLAG_CLEAN_UP_CACHE:
            Io.Out.print_progress(
                "Cleaning up",
                Io.Format.format('Fg.red', '-'),
                Io.Format.format('Fg.yellow', 'C'),
                " ",
                1
            )

            verbose_flag: str = ""
            
            if FLAG_BE_VERBOSE:
                verbose_flag: str = "v"

            # This part of the code is very dangerous.
            # Do not touch this.
            Os.system(f"rm -r{verbose_flag} {Sys.argv[0]}/__pycache__")
            Os.system(f"rm -r{verbose_flag} {Sys.argv[0]}/deps/__pycache__")

        Io.Out.print_delayed(
            f"{Io.Format.Fg.light_green}PyTales{Io.Format.reset} has terminated.\n"
            "Thanks for playing. Farewell.",
            2
        )

        return

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

try:
    import deps.game as Game
    Game: object = Game.Game()
except Exception as e:
    print(
        "An error occured in deps/event.py while importing deps/game.py"
        f"\n{e}"
    ); exit()

try:
    import deps.io as Io
    Io: object = Io.Io()
except Exception as e:
    print(
        "An error occured in deps/event.py while importing deps/io.py"
        f"\n{e}"
    ); exit()

try:
    import deps.player as Player
    Player: object = Player.Player()
except Exception as e:
    print(
        "An error occured in deps/event.py while importing deps/player.py"
        f"\n{e}"
    ); exit()
