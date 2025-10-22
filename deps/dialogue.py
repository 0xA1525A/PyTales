# pytales/deps/dialogue.py

"""
This file contains dialogue related components.
"""

class Dialogue:
    """
    This class contains dialogues and pre-formatted colours string.
    """

    class Orator:
        pytales: str = Io.Format.format("Fg.light_green", "PyTales")

    class Message:
        a = None

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

try:
    import deps.io as Io
    Io: object = Io.Io()
except Exception as e:
    print(
        "An error occured in deps/dialogue.py while importing deps/io.py"
        f"\n{e}"
    ); exit()
