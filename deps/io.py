# pytales/deps/io.py

"""
This is PyTales's custom-made IO (input/output) handler dependency.
"""

# Importing built-in modules.

import time as Time
import os as Os
import random as Random
import math as Math
import re as Re

from functools import lru_cache

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

@lru_cache(maxsize = None)
class Io:
    """
    This class contains both input and output handler of PyTales.
    """
    
    class In:
        """
        This class contains PyTales's input handler.
        """

        @classmethod
        def input_delayed(
            self,
            prompt: str,
            duration_sec: float
        ) -> str:
            """
            This function upgrades Python's built-in input() function by adding a delay in the-
            prompt. Making the input feels more natural.
            """

            while True:
                Io.Out.print_delayed(f"{prompt}\\", duration_sec)
                
                try:
                    input_value: str = str(input()).strip()

                except:
                    print(f"{Io.Format.Fg.red}Input error.{Io.Format.reset}")
                    exit()

                else:
                    if input_value[:len(Game.Command.prefix)] == Game.Command.prefix:
                        Game.Command.execute(input_value[len(Game.Command.prefix):])
                        continue

                    return input_value.strip()

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def input_limited(
            self,
            prompt: str,
            warning_msg: str,
            options: str|list,
            duration_sec: float,
            option_separator: str = "/"
        ) -> dict:
            """
            This function adds an ability to limit the accepted input.
            """

            if isinstance(options, list):
                options: list = [value.lower() for value in list(map(str, options))]
            else:
                options: list = [options.lower()]


            prompt += "\n"
            prompt_suffix: str = "["

            for value in options:
                prompt_suffix += f"{value}{option_separator}"

            prompt_suffix: str = f"{prompt_suffix[:-1]}] "

            Io.Out.print_delayed(
                f"{prompt}\\",
                duration_sec * 0.9
            )

            while True:
                input_value: str = self.input_delayed(
                    prompt_suffix,
                    duration_sec * 0.1
                ).lower()

                if input_value[:len(Game.Command.prefix)] == Game.Command.prefix:
                    Game.Command.execute(input_value[len(Game.Command.prefix):])
                    continue

                if input_value not in options:
                    Io.Out.print_delayed(
                        Io.Format.format("Fg.red", warning_msg),
                        0.5
                    )
                    continue

                return {"index": options.index(input_value), "content": input_value}
        
        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def input_choice(
            self,
            prompt: str,
            warning_msg: str,
            choices: str|list,
            indent_size: int,
            duration_sec: float
        ) -> dict:
            """
            Unlike Io.In.input_limited() function. This function will break-down the list of-
            choices into separated each its own choice with its own iterator/index value.
            """

            max_index_digit: int = len(str(len(choices) + 1))
            is_has_no_prompt: bool = prompt.strip() == ""

            for iter, choice in enumerate(choices):
                choice_index: str = str(iter + 1)
                prompt += f"\n{' ' * indent_size}"
                prompt += f"[{' ' * (max_index_digit - len(str(iter)))}{iter + 1}]"
                prompt += f" {choices[iter]}"

            prompt += "\n"

            if is_has_no_prompt:
                prompt: str = prompt[1:]

            if len(choices) == 1:
                choice_range: str = "[1] "
            else:
                choice_range: str = f"[1-{len(choices)}] "

            Io.Out.print_delayed(prompt, duration_sec)

            while True:
                input_value: str = Io.In.input_delayed(
                    choice_range,
                    duration_sec / len(choices)
                )

                if input_value[:len(Game.Command.prefix)] == Game.Command.prefix:
                    Game.Command.execute(input_value[len(Game.Command.prefix):])
                    continue

                try:
                    input_value: int = int(input_value)

                    if input_value <= 0:
                        raise Exception

                    chosen_choice: str = choices[input_value-1]
                except:
                    Io.Out.print_delayed(Io.Format.format("Fg.red", warning_msg), 0.5)
                    continue
                else:
                    return {"index": input_value - 1, "content": chosen_choice}

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def input_range(
            cls,
            prompt: str,
            warning_msg: str,
            min: int,
            max: int,
            duration_sec: float
        ) -> int:
            """
            This function allows input to be within determined range.
            """

            if min > max:
                min, max = max, min

            Io.Out.print_delayed(
                f"On the scale of {min} to {max}, {prompt}",
                True,
                duration_sec * 0.75
            )

            prompt: str = [f"[{min}-{max}] ", f"[{max}] "][int(min == max)]

            while True:
                input_value: str = cls.input_delayed(prompt, duration_sec * 0.25)

                if input_value[:len(Game.Command.prefix)] == Game.Command.prefix:
                    Game.Command.execute(input_value[len(Game.Command.prefix):])
                    continue

                try:
                    input_value: int = int(input_value)

                    if input_value not in range(min, max):
                        raise Exception
                except:
                    Io.Out.print_delayed(Io.Format.format("Fg.red", warning_msg), 0.5)
                    continue
                else:
                    return input_value

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Out:
        """
        This class contains PyTales's output formatter and handler.
        """

        @classmethod
        def clear(self) -> None:
            """
            Obviously. This function clears the output viewport.
            """

            Os.system("clear")

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def print_delayed(
            self,
            message: str,
            duration_sec: float,
            pause_on_punc: bool = True
        ) -> None:
            """
            This function upgrades Python's default print() function by adding delayed into-
            each charactater, this is done to make output look more natural.
            """

            if duration_sec == 0:
                print(message)
                return

            if len(message) == 0:
                message: str = "..."

            def_char_delay: float = duration_sec / len(message)
            long_char_delay: float = def_char_delay * 2
            short_char_delay: float = def_char_delay * 0.5

            char_delay: float = def_char_delay

            if message[-1] == "\\":
                message: str = message[:-1]
            else:
                message += "\n"

            for char in message:
                match char:
                    case "\\":
                        Time.sleep(def_char_delay * 10)
                        continue
                    case "\0":
                        char_delay: float = long_char_delay
                        continue
                    case "\1":
                        char_delay: float = def_char_delay
                        continue
                    case "\2":
                        char_delay: float = short_char_delay
                        continue

                print(char, end = "", flush = True)
                Time.sleep(char_delay)

                if pause_on_punc:
                    match char:
                        case ".":
                            Time.sleep(def_char_delay * 20)
                        case ",":
                            Time.sleep(def_char_delay * 10)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def print_delayed_newline(
            self,
            message: str,
            duration_sec: float
        ) -> None:
            """
            This function works the same way as Io.Out.print_delayed(), but instead of delay-
            in between each letter, it delays between each word separated by whitespace.
            """

            message: list = message.split("\n")

            line_delay: float = duration_sec / len(message)

            for line in message:
                print(line)
                Time.sleep(line_delay)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def print_dialogue(
            self,
            orator: str,
            message: str,
            duration_sec: float
        ) -> None:
            """
            This function implements Io.Out.print_delayed but with additional function.
            Adds a trigger that will add indentation into newline escape-character (\n),
            and aswell a speaker's name into it.
            """

            prefix: str = f"{orator}: "
            indent: str = " " * len(prefix)
            messsage: str = message.replace("\n", f"\n{indent}")

            if duration_sec == 0:
                print(f"{prefix}{message}")
                return

            print(prefix, end="", flush=True)
            self.print_delayed(message, duration_sec)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def print_boxxed(
            self,
            title: str,
            message: str,
            width_char: int,
            duration_sec: float
        ) -> None:
            """
            This function print a message in a formatted box.
            """

            
            def visible_len(text: str) -> int:
                """
                This sub-function will count length of only visible characters.
                This helps avoiding default Python's len() function behaviour that-
                counts every single character including invisible ones.
                """
                return len(Re.compile(r'\033\[[0-9;]*m').sub('', text))

            titile: str = f"{Io.Format.bold}{title}{Io.Format.reset}"

            if width_char < 3:
                width_char = int(round(Os.get_terminal_size().width / 2))

            if width_char == 0:
                width_char = 70

            hor_border: str = f"+{'-' * (width_char - 2)}+"

            boxxed_msg: str = hor_border
            i: int = 0

            title_space = (width_char - 4 - visible_len(title)) // 2

            boxxed_msg += f"\n| {' '* title_space}{title}"
            boxxed_msg += f"{' ' * (width_char - 4 - title_space - visible_len(title))} |"
            boxxed_msg += f"\n{hor_border}"

            while i < len(message):
                newline_index: int = message.find("\n", i, width_char - 4 + i)

                if newline_index != -1:
                    line: str = message[i:newline_index]
                    i: int = newline_index + 1

                else:
                    j: int = width_char - 4 + i
                    line: str = message[i:j]
                    i = j

                boxxed_msg += f"\n| {line + ' ' * (width_char - 4 - visible_len(line))} |"

            boxxed_msg += f"\n{hor_border}"

            if duration_sec == 0:
                print(boxxed_msg)
                return

            self.print_delayed_newline(boxxed_msg, duration_sec)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def print_progress(
            self,
            label: str,
            loader_tail: str,
            loader_head: str,
            loader_void: str,
            duration_sec: float
        ) -> None:
            """
            This function displays an animated progress bar.
            """

            progress_delay: float = duration_sec / 100
            dot_amount: int = 1

            for i in range(100):
                print(
                    f"\r[{' ' * (3 - len(str(i)))}{Io.Format.Fg.yellow}{i}%{Io.Format.reset}]"
                    f" [{loader_tail * Math.floor(i / 2)}{loader_head}"
                    f"{loader_void * Math.floor((99 - i) / 2)}]"
                    f" {label}{'.' * dot_amount}{' ' * (3 - dot_amount)}",
                    end="",
                    flush=True
                )

                if dot_amount == 3:
                    dot_amount = 0

                dot_amount += 1

                Time.sleep(progress_delay)

            Time.sleep(progress_delay)
            print(
                f"\r[{Io.Format.Fg.light_green}Done{Io.Format.reset}] [{loader_tail * 50}]" 
                f" {label}.  "
            )

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def draw_animation(
            self,
            frames: list,
            duration_sec: float
        ) -> None:
            """
            This function handle task that require displaying ascii art that has-
            multiple frames.
            """

            frame_delay: float = duration_sec / len(frames)

            for frame in frames:
                self.clear()
                print(frame)

                Time.sleep(frame_delay)

            self.clear()
            return

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Format:
        """
        This class contains special escape-characters that allow the program to output-
        in colours.
        """

        reset = "\033[0m"
        reset_bold = "\033[22m"
        reset_dim = "\033[22m"
        reset_italic = "\033[23m"
        reset_underline = "\033[24m"
        reset_blink = "\033[25m"
        reset_inverse = "\033[27m"
        reset_invisible = "\033[28m"
        reset_strikethrough = "\033[29m"
        reset_overline = "\033[55m"

        bold = "\033[01m"
        dim = "\033[02m"
        italic = "\033[03m"
        underline = "\033[04m"
        blink = "\033[05m"
        inverse = "\033[07m"
        invisible = "\033[08m"
        strikethrough = "\033[09m"
        double_underline = "\033[21m"
        overline = "\033[53m"

        # If more than 1 effect needs to be applied.
        # Use ; to separate each effect, and end the sequence with the letter "m".
        # For example: bold + blink = \033[01;05m
        #              bold + italic + blink = \033[01;03;05m

        @classmethod
        def format(
            cls,
            effects: str|list,
            text: str
        ) -> str:
            """
            This function formats, and applies effects into a given string.
            """

            if isinstance(effects, str):
                effects: list = [effects]

            escseq: str = ""
            for effect in effects:
                parts: list = effect.split(".")
                obj: object = cls

                for part in parts:
                    obj: object = getattr(obj, part, None)

                    if obj is None:
                        break

                if obj is not None:
                    escseq += obj

            return f"{escseq}{text}{cls.reset}"
        
        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        class Fg:
            """
            This class contains escape-characters that will format the foreground content.
            """

            black = "\033[30m"
            red = "\033[31m"
            green = "\033[32m"
            orange = "\033[33m"
            blue = "\033[34m"
            purple = "\033[35m"
            cyan = "\033[36m"
            light_grey = "\033[37m"
            dark_grey = "\033[90m"
            light_red = "\033[91m"
            light_green = "\033[92m"
            yellow = "\033[93m"
            light_blue = "\033[94m"
            pink = "\033[95m"
            light_cyan = "\033[96m"

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        class Bg:
            """
            This class contains escape-characters that will format the background content.
            """

            black = "\033[40m"
            red = "\033[41m"
            green = "\033[42m"
            orange = "\033[43m"
            blue = "\033[44m"
            purple = "\033[45m"
            cyan = "\033[46m"
            light_grey = "\033[47m"

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        class Cursor:
            """
            This class contains escape-characters that will format the cursor.
            """

            save_position = "\033[s"
            restore_position = "\033[u"
            invisible = "\033[?25l"
            visible = "\033[?25h"
            move_to_home = "\033[H"
        
        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        class Term:
            """
            This class contains escape-characters that will format the terminal viewport.
            """

            clear = "\033[J"
            clear_line = "\033[2K"

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

try:
    import deps.game as Game
    Game: object = Game.Game()
except Exception as e:
    print(
        "An error occured in deps/io.py while importing deps/game.py"
        f"\n{e}"
    ); exit()
