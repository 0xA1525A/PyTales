# pytales/deps/player.py

"""
This is PyTales's player information handler.
"""

# Importing built-in modules.

import time as Time
import os as Os
import random as Random
import sys as Sys

from functools import lru_cache
from deps.const import *

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

@lru_cache(maxsize=None)
class Player:
    """
    This class contains player's character's information and its generation/modification-
    functions.

    Note: Every value in the integer/float value must be greater or equals to 0,
          hence every default value here is set as -1 because it is an invalid value,
          and these values themselves can be checked wether or not it is prepared.
    """

    class Identity:
        """
        This class contains player's identity information and its generation and/modification-
        functions.
        """

        id: str = ""
        first_name: str = ""
        last_name: str = ""
        nickname: str = ""
        dob: list = []
        age: int = -1
        death_age: int = -1
        biological_gender: int = -1
        sexual_orientation: int = -1
        pronounce: int = -1
        religion: int|None = -1
        game_class: int = -1

        @classmethod
        def generate_id(cls) -> None:
            """
            This function generates ID-number for the player.
            """

            cls.id = f"{Random.randint(1, 9)}-{Random.randint(1_000, 9_999)}-"
            cls.id += f"{Random.randint(10_000, 99_999)}-{10, 99}-{1, 9}"

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_name(cls) -> None:
            """
            This function generates player's first name, last name and nickname.
            """

            if Player.is_everything_random:
                if cls.biological_gender == -1:
                    cls.generate_gender()

                if cls.biological_gender == 0:
                    first_names: list = [
                        "a", "b"
                    ]
                    last_names: list = [
                        "c", "d"
                    ]
                    nicknames: list = [
                        "e", "f"
                    ]
                else:
                    first_name: list = [
                        "a", "b"
                    ]
                    last_names: list = [
                        "c", "d"
                    ]
                    nicknames: list = [
                        "e", "f"
                    ]

                cls.first_name = Random.choice(first_names)
                cls.last_name = Random.choice(last_names)
                cls.nickname = Random.choice(nicknames)

                return

            cls.first_name = Io.In.input_delayed("First name: ", 1).capitalize()
            cls.last_name = Io.In.input_delayed("Last name: ", 1).capitalize()
            cls.nickname = Io.In.input_delayed("Nickname: ", 1).capitalize()

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_dob(cls) -> None:
            """
            This function generates player's date of birth, age and death age.
            """

            if Player.Status.luckiness == -1:
                Player.Status.generate_luckiness()

            if cls.biological_gender == -1:
                cls.generate_gender()

            birth_month: int = Random.randint(1, 12)

            if birth_month in [1, 3, 5, 7, 8, 10, 12]:
                birth_date: int = Random.randint(1, 31)
            elif birth_month in [4, 6, 9, 11]:
                birth_date: int = Random.randint(1, 30)
            elif birth_month == 2:
                birth_date: int = Random.randint(1, [28, 28, 28, 29][Random.randint(0, 3)])

            cls.dob = [birth_date, birth_month]

            cls.age = Random.randint(17, 20)

            cls.death_age = [
                Random.randint(70, 85),
                Random.randint(80, 95)
            ][cls.biological_gender]

            if Player.Status.luckiness > 95:
                cls.death_age += Random.randint(11, 15)
            elif Player.Status.luckiness > 90:
                cls.death_age += Random.randint(5, 10)
            elif Player.Status.luckiness < 10:
                cls.death_age -= Random.randint(5, 10)
            elif Player.Status.luckiness < 5:
                cls.death_age -= Random.randint(11, 15)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_gender(cls) -> None:
            """
            This function generates player's biological gender, sexual orientation-
            and pronounce.
            """

            cls.biological_gender = Random.randint(0, 1)

            if Player.is_everything_random:
                cls.sexual_orientation = Random.randint(0, 1)
            else:
                cls.sexual_orientation = Io.In.input_choice(
                    "What's your sexual orientation?",
                    "That's not a valid choice. If you're not a straight male nor female,"
                    "please select \"[2] LGBTQ+\"",
                    ["Straight", "LGBTQ+"],
                    4,
                    2
                )["index"]

            cls.pronounce = [cls.biological_gender, 2][cls.sexual_orientation]

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_religion(cls) -> None:
            """
            This function generates player's religion and their religiousness.
            """

            if cls.is_everything_random:
                cls.religion = [
                    Random.randint(0, len(Enum.Player.Identity.religion)-1),
                    None
                ][int(Random.randint(0, 9) == 0)]

                cls.religiousness = [Random.randint(1, 10), 0][cls.religion == None]
                
                return

            religions: list = [
                religion.capitalize() for religion in Enum.Player.Identity.religion
            ]; religions.append(["I have no religions.", "I don't know. Pick one for me."])

            cls.religion = Io.In.input_choice(
                "What's your religion?",
                "That's not a valid choice.",
                religions,
                4,
                2
            )["index"]

            if cls.religion == len(religions)-1:
                cls.religion = [
                    Random.randint(0, len(Enum.Player.Identity.religion)-1),
                    None
                ][int(Random.randint(0, 9) == 0)]
            elif cls.religion == len(religions)-2:
                cls.religion = None

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_game_class(cls) -> None:
            """
            This function generates player's in-game class.
            """

            if Player.is_everything_random:
                cls.game_class = Random.randint(0, len(Enum.Player.Identity.game_class)-1)
                
                return

            game_classes: list = []
            for game_class in Enum.Player.Identity.game_class:
                game_classes += append(game_class.capitalize().replace("_", " "))

            cls.game_class = Io.In.input_choice(
                "Which one is your favourite type?",
                "That's not a valid choice.",
                game_classes,
                4,
                2
            )["index"]

            return

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Personality:
        preferences: list = []
        socialability: int = -1
        religiousness: int = -1
        maturity: int = -1
        creativity: int = -1
        leadership: int = -1
        patience: int = -1
        humor: int = -1
        openness: int = -1
        ambition: int = -1
        empathy: int = -1
        integrity: int = -1
        self_esteem: int = -1
        self_confidence: int = -1

        @classmethod
        def generate_preference(cls) -> None:
            """
            This function generates player's preference.           
            """

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_socialability(cls) -> None:
            """
            This function generates player's socialability.
            """

            cls.socialability = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_maturity(cls) -> None:
            """
            This function generates player's maturity.
            """

            cls.maturity = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_religiousness(cls) -> None:
            """
            This function generates player's religiousness.
            """

            if Player.is_everything_random:
                Player.Identity.religiousness = [
                    Random.randint(1, 100),
                    None
                ][int(Player.Identity.religion != None)]

                return

            if Player.Identity.religion != None:
                cls.religiousness = Io.In.input_range("How religious you are?", 1, 100, 1.5)
            else:
                cls.religiousness = None

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_creativity(cls) -> None:
            """
            This function generates player's creativity.
            """

            cls.creativity = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_leadership(cls) -> None:
            """
            This function generates player's leadership.
            """

            cls.leadership = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_patience(cls) -> None:
            """
            This function generates player's patience.
            """

            if cls.maturity == -1:
                cls.generate_maturity()

            cls.patience = Random.randint(0, 100)

            if cls.maturity > 90:
                cls.patience += Random.randint(11, 15)
            elif cls.maturity > 75:
                cls.patience += Random.randint(5, 10)
            elif cls.maturity > 10:
                cls.patience -= Random.randint(5, 10)
            else:
                cls.patience -= Random.randint(11, 15)

            cls.patience = max(0, min(cls.patience, 100))

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_humor(cls) -> None:
            """
            This function generates player's humor.
            """

            cls.humor = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_openness(cls) -> None:
            """
            This function generates player's openness.
            """

            cls.openness = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_ambition(cls) -> None:
            """
            This function generates player's ambition.
            """

            cls.ambition = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_empathy(cls) -> None:
            """
            This function generates player's empathy.
            """

            cls.empathy = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_integrity(cls) -> None:
            """
            This function generates player's integrity.
            """

            cls.integrity = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_self_esteem(cls) -> None:
            """
            This function generates player's self-esteem.
            """

            cls.self_esteem = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_self_confidence(cls) -> None:
            """
            This function generates player's self-confidence.
            """

            if cls.self_esteem == -1:
                cls.generate_self_esteem()

            if cls.socialability == -1:
                cls.generate_socialability()

            cls.self_confidence = Random.randint(0, 100)

            if cls.self_esteem > 75:
                cls.self_confidence += Random.randint(11, 15)
            elif cls.self_esteem > 50:
                cls.self_confidence += Random.randint(5, 10)
            elif cls.self_esteem > 25:
                cls.self_confidence -= Random.randint(5, 10)
            else:
                cls.self_confidence -= Random.randint(11, 15)

            cls.self_confidence = max(0, min(cls.self_confidence, 100))

            if cls.socialability > 75:
                cls.self_confidence += Random.randint(5, 10)
            elif cls.socialability < 25:
                cls.self_confidence -= Random.randint(5, 10)

            cls.self_confidence = max(0, min(cls.self_confidence, 100))

            return

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Status:
        physical_strength: int = -1
        mental_strength: int = -1
        physical_stress: int = -1
        mental_stress: int = -1
        health_point: int = -1
        energy: int = -1
        rest_hour: int = -1
        intelligence: int = -1
        luckiness: int = -1
        happiness: int = -1
        anxiety: int = -1
        hopeness: int = -1
        charisma: int = -1
        social_class: int = -1
        popularity: int = -1
        effects: list = []

        @classmethod
        def generate_physical_strength(cls) -> None:
            """
            This function generates player's physical strength.
            """

            cls.physical_strength = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_mental_strength(cls) -> None:
            """
            This function generates player's mental strength.
            """

            cls.mental_strength = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_physical_stress(cls) -> None:
            """
            This function generates player's physical stress.
            """

            cls.physical_stress = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_mental_stress(cls) -> None:
            """
            This function generates player's mental stress.
            """

            cls.mental_stress = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_energy(cls) -> None:
            """
            This function generates player's energy.
            """

            if cls.luckiness == -1:
                cls.generate_luckiness()

            if cls.physical_strength == -1:
                cls.generate_physical_strength()

            if cls.physical_stress == -1:
                cls.generate_physical_stress()

            if cls.mental_stress == -1:
                cls.generate_mental_stress()

            if cls.rest_hour == -1:
                cls.generate_rest_hour()

            cls.energy = Random.randint(5_000, 10_000)

            if cls.luckiness > 75:
                cls.energy += Random.randint(1_000, 2_500)
            elif cls.luckiness > 50:
                cls.energy += Random.randint(500, 1_500)
            elif cls.luckiness > 25:
                cls.energy -= Random.randint(500, 1_000)
            else:
                cls.energy -= Random.randint(1_000, 1_500)

            if cls.physical_strength > 90:
                cls.energy += Random.randint(1_000, 2_500)
            elif cls.physical_strength > 75:
                cls.energy += Random.randint(500, 1_000)

            if cls.physical_stress > 90:
                cls.energy -= round(cls.energy * 0.25)
            elif cls.physical_stress > 75:
                cls.energy -= round(cls.energy * 0.125)
            elif cls.physical_stress > 50:
                cls.energy -= round(cls.energy * 0.1)

            cls.energy = max(0, cls.energy)

            if cls.mental_stress > 90:
                cls.energy -= round(cls.energy * 0.35)
            elif cls.mental_stress > 75:
                cls.energy -= round(cls.energy * 0.175)
            elif cls.mental_stress > 35:
                cls.energy -= round(cls.energy * 0.1)
            
            cls.energy = max(0, cls.energy)

            if cls.rest_hour < 6:
                cls.energy -= Random.randint(500, 1_000) * (6 - cls.rest_hour)
            elif cls.rest_hour > 8:
                cls.energy -= Random.randint(500, 1_000) * (cls.rest_hour - 8)
            else:
                cls.energy += Random.randint(500, 1_000)

            cls.energy = max(0, cls.energy)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_rest_hour(cls) -> None:
            """
            This function generates player's rest hour.
            """

            cls.rest_hour = Random.randint(0, 10)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_intelligence(cls) -> None:
            """
            This function generates player's intelligence.
            """

            cls.intelligence = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_luckiness(cls) -> None:
            """
            This function generates player's luckiness.
            """

            cls.luckiness = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_happiness(cls) -> None:
            """
            This function generates player's happiness.
            """

            if cls.social_class == -1:
                cls.generate_social_class()

            if cls.intelligence == -1:
                cls.generate_intelligence()

            if cls.physical_stress == -1:
                cls.generate_physical_stress()

            if cls.mental_stress == -1:
                cls.generate_mental_stress()

            cls.happiness = [
                Random.randint(0, 100),
                Random.randint(25, 100),
                Random.randint(50, 100)
            ][cls.social_class]

            if cls.intelligence > 90:
                cls.happiness -= round(cls.happiness * 0.25)
            elif cls.intelligence > 75:
                cls.happiness -= round(cls.happiness * 0.125)
            elif cls.intelligence > 50:
                cls.happiness -= round(cls.happiness * 0.1)

            cls.happiness = max(0, cls.happiness)

            if cls.physical_stress > 90:
                cls.happiness -= round(cls.happiness * 0.25)
            elif cls.physical_stress > 75:
                cls.happiness -= round(cls.happiness * 0.125)
            elif cls.physical_stress > 50:
                cls.happiness -= round(cls.happiness * 0.1)
            elif cls.happiness < 10:
                cls.happiness += round(cls.happiness * 0.125)

            cls.happiness = max(0, min(cls.happiness, 100))

            if cls.mental_stress > 90:
                cls.happiness -= round(cls.happiness * 0.35)
            elif cls.mental_stress > 75:
                cls.happiness -= round(cls.happiness * 0.175)
            elif cls.mental_stress > 35:
                cls.happiness -= round(cls.happiness * 0.1)
            elif cls.mental_stress < 10:
                cls.happiness += round(cls.happiness * 0.175)

            cls.happiness = max(0, min(cls.happiness, 100))

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_anxiety(cls) -> None:
            """
            This function generates player's anxiety.
            """

            cls.anxiety = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_hopeness(cls) -> None:
            """
            This function generates player's hopeness and aswell their hopelessness.
            """

            cls.hopeness = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_charisma(cls) -> None:
            """
            This function generates player's charisma.
            """

            if Player.Appearance.attractivity == -1:
                Player.Appearance.generate_attractivity()

            cls.charisma = Random.randint(0, 100)

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_social_class(cls) -> None:
            """
            This function generates player's social class.
            """

            if cls.luckiness == -1:
                cls.generate_luckiness()

            if cls.luckiness > 75:
                social_classes: list = [0, 0, 0, 0, 1, 1, 1 ,1, 1, 2]
            elif cls.luckiness < 25:
                social_classes: list = [0, 0, 1, 1, 1, 1, 1, 1, 2, 2]
            else:
                social_classes: list = [0, 1, 1, 1, 1, 1, 1, 2, 2, 2]

            cls.social_class = social_classes[Random.randint(0, 9)]

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_popularity(cls) -> None:
            """
            This function generates player's popularity.
            """

            if Player.Appearance.attractivity == -1:
                Player.Appearance.generate_attractivity()

            if Player.Personality.charisma == -1:
                Player.Personality.generate_charisma()

            if Player.Personality.socialability == -1:
                Player.Personality.generate_socialability()

            weighted_attractivity: float = Player.Appearance.attractivity * 0.5
            weighted_charisma: float = Player.Personality.charisma * 0.5
            weighted_socialability: float = Player.Personality.socialability * 0.5

            cls.popularity = max(0, min(round(
                (weighted_attractivity + weighted_charisma + weighted_socialability) / 1.5
            ), 100))

            return

        # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

        @classmethod
        def generate_effect(cls) -> None:
            """
            This function generates player's effect.
            This function should be called once, when the player's character is being generated
            This function can also generates absolutely nothing if the condition is just right.
            
            Again, THIS FUNCTION IS NOT MEANT TO BE USED AS A SO-CALLED EFFECT PLAYER EFFECT-
            MANAGER. PLEASE USE CONCISELY, THIS FUNCTION WILL ABSOLUTELY BROKE THE PLAYER'S -
            BALANCE IF IS CALLED MORE THAN ONCE.
            """

            if Player.Personality.self_esteem == -1:
                Player.Personality.generate_self_esteem()

            if Player.Status.mental_strength == -1:
                Player.Status.generate_mental_strength()

            if Player.Status.mental_stress == -1:
                Player.Status.generate_mental_stress()

            if Player.Stauts.physical_strength == -1:
                Player.Status.generate_physical_strength()

            if Player.Status.physical_stress == -1:
                Player.Status.generate_physical_stress()
            
            weighted_self_esteem: float = Plater.Personality.self_esteem * 0.5
            weighted_mental_strength: float = Player.Status.mental_strength * 1
            weighted_mental_stress: float = Player.Status.mental_stress * 0.5
            weighted_physical_strength: float = Player.Status.physical_strength * 1
            weighted_physical_stress: float = Player.Status.physical_stress * 0.125

            # Finish this pls.

            return

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Appearance:
        body_type: int = -1
        tall_cm: int = -1
        weight_kg: int = -1
        attractivity: int = -1
        tattoo: int = -1
        piercing: int = -1

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Financial:
        cash_balance: float = -1.0
        debt: float = -1.0
        bank_account_balance: float = -1.0
        is_bank_account_available: bool = False

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Inventory:
        capacity: float = -1.0
        items: list = []

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Outfit:
        head_wear: list = []
        face_wear: list = []
        body_wear: list = []
        back_wear: list = []
        bottom_wear: list = []
        foot_wear: list = []
        accessories: list = []

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Relationship:
        couples: list = []
        friends: list = []
        enemies: list = []

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Skill:
        soft_skills: list = []
        hard_skills: list = []
        special_talents: list = []

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Online:
        reputation: int = -1
        follower_amount: int = -1
        influencial: int = -1

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Education:
        is_studying: bool = False
        education_level: int = -1
        education_field: str = ""
        education_experiences: list = []

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Career:
        is_employed: bool = False
        current_position: str = ""
        job_title: str = ""
        job_field: str = ""
        workplace: str = ""
        work_experiences: list = []
        salary: float = -1.0

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @classmethod
    def construct_info(cls) -> None:

        cls.is_everything_random = bool(
            abs(int(Io.In.input_choice(
                "Do you wanna create your own character?",
                "That's not a valid choice.",
                ["Yes! Let me create my own!", "Nah, thanks. Just create one for me."],
                4,
                2
            )["index"]) - 1)
        )

        Player.Identity.generate_id()

        return

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @classmethod
    def load_info_from_file(cls) -> None:
        """
        This function load player info from file.
        """

        return

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

try:
    import deps.io as Io
    Io: object = Io.Io()
except Exception as e:
    print(
        "An error occured in deps/player.py while importing deps/io.py"
        f"\n{e}"
    ); exit()

try:
    import deps.enum as Enum
    Enum: object = Enum.Enum()
except Exception as e:
    print(
        "An error occured in deps/player.io while importing deps/enum.py"
        f"\n{e}"
    ); exit()
