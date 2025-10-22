class Enum:
    """
    This class contains all the PyTales's enum.
    """
    
    class Player:
        """
        Player's information related enums.
        """

        class Identity:
            """
            Player's identity information related enums.
            """

            biological_gender: list = ["male", "female"]
            pronounce: list = [
                ["he", "him", "his"],
                ["she", "her", "hers"],
                ["they", "them", "their"]
            ]
            religion: list = [
                "christianity", "islam", "buddhism",
                "hinduism", "judaism", "jainism",
                "sikhism", "taoism", "shinto", "bacon"
            ]

        class Outfit:

            x = 10

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Npc:
        
        x = 10

