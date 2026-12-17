# Player can choose color, character, or both
# 6 balls are spun, and stay on the table
# Any hits are payouts
# Payouts are reduced based on remaining slots (payout = bet / slots)
#   might be incorrect, could be based on "how many winning slots are on the table that match the conditions"
# characters are - Chocobo, Tonberry, Moogle, Cactaur
# colors are - red green blue ?
# only cares about paying 1 coin or 3 coins
# color is 3x
# character is 4x
# color & character is 12x

from dataclasses import dataclass
from enum import IntEnum, auto, Enum, StrEnum
import random

class Color(StrEnum):
    RED = "❤️ " ## Red Heart Base Heart
    GREEN = "💚"
    BLUE = "💙"

class Chara(StrEnum):
    CHOCOBO = "🐣"
    MOOGLE = "🦇"
    SABOTENDER = "🌵"
    TONBERRY = "🔪"

@dataclass
class Slot():
    chara: Chara
    color: Color

@dataclass
class Table():
    empty: list[Slot]
    fills: list[Slot]

    @staticmethod
    def from_template():
        empty = []

        for color in Color:
            for chara in Chara:
                empty.append(
                    Slot(
                        color=color,
                        chara=chara
                    )
                )

        return Table(
            empty=empty,
            fills=[]
            )
    
    def gamble(self, coins: int, slot: Slot):
        slots = []
        if slot.chara is None:
            for chara in Chara:
                nex = Slot(
                    chara=chara,
                    color=slot.color
                )
                if nex in self.empty:
                    slots.append(nex)
        elif slot.color is None:
            for color in Color:
                nex = Slot(
                    chara=slot.chara,
                    color=color
                )
                if nex in self.empty:
                    slots.append(nex)
        else:
            if slot in self.empty:
                slots.append(nex)

        remaining = len(slots)
        if(remaining == 0):
            return coins # You already won

        multiplier = [12, 6, 4, 3][remaining-1]
        choice = random.choice(self.empty)
        self.empty.remove(choice)
        self.fills.append(choice)
        if choice in slots:
            return coins * multiplier
        else:
            return 0