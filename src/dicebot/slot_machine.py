import random
from enum import Enum
from dataclasses import dataclass
from collections import deque

class Symbol():
    JACKPOT = "🌟"
    BAR = "🎴"
    FLOWER_1 = "🌸"
    FLOWER_2 = "💮"
    FLOWER_3 = "🌺"
    CHERRY = "🍒"

class Reel():
    def __init__(self, symbols):
        symbols = deque(symbols)
        symbols.rotate(
            random.randrange(0, len(symbols))
        )

        self.top = symbols[0]
        self.center = symbols[1]
        self.bottom = symbols[2]

@dataclass
class PlayArea():
    left: Reel
    middle: Reel
    right: Reel

    @staticmethod
    def atRandom():
        left = Reel([
            Symbol.JACKPOT, Symbol.FLOWER_1, Symbol.FLOWER_2, Symbol.BAR, Symbol.CHERRY,
            Symbol.JACKPOT, Symbol.FLOWER_2, Symbol.FLOWER_3, Symbol.BAR, Symbol.CHERRY,
            Symbol.JACKPOT, Symbol.FLOWER_1, Symbol.FLOWER_3, Symbol.BAR, Symbol.CHERRY,
            Symbol.JACKPOT, Symbol.FLOWER_1, Symbol.FLOWER_2, 
        ])

        middle = Reel([
            Symbol.JACKPOT, Symbol.FLOWER_2, Symbol.CHERRY, Symbol.FLOWER_3, Symbol.FLOWER_1,
            Symbol.BAR, Symbol.CHERRY, Symbol.FLOWER_2, Symbol.FLOWER_3, Symbol.CHERRY,
            Symbol.BAR, Symbol.FLOWER_2, Symbol.FLOWER_3, Symbol.CHERRY, Symbol.FLOWER_1,
            Symbol.JACKPOT, Symbol.FLOWER_2, Symbol.CHERRY,
        ])

        right = Reel([
            Symbol.JACKPOT, Symbol.FLOWER_3, Symbol.FLOWER_2, Symbol.CHERRY, Symbol.FLOWER_1,
            Symbol.FLOWER_3, Symbol.FLOWER_2, Symbol.CHERRY, Symbol.FLOWER_1, Symbol.FLOWER_3,
            Symbol.FLOWER_2, Symbol.CHERRY, Symbol.FLOWER_1, Symbol.FLOWER_3, Symbol.BAR,
            Symbol.JACKPOT, Symbol.FLOWER_3, Symbol.FLOWER_2,
        ])

        return PlayArea(
            left = left,
            middle = middle,
            right = right,
        )

@dataclass
class Line():
    symbols: Symbol[3]
    scores = {
        Symbol.JACKPOT : 300,
        Symbol.BAR : 100,
        Symbol.FLOWER_1 : 15,
        Symbol.FLOWER_2 : 15,
        Symbol.FLOWER_3 : 15,
        Symbol.CHERRY : 8,
    }

    def __str__(self):
        return f"{self.symbols[0]}{self.symbols[1]}{self.symbols[2]}"

    def getScore(self):

        if(self.symbols[0] == self.symbols[1] == self.symbols[2]):
            return Line.scores.get(self.symbols[0], 0)
        return 0

class SlotMachine():

    def __init__(self):
        self.playArea = PlayArea.atRandom()
        self.lines = [
            Line(symbols=[
                self.playArea.left.center, 
                self.playArea.middle.center, 
                self.playArea.right.center, 
            ]),
            Line(symbols=[
                self.playArea.left.top, 
                self.playArea.middle.top, 
                self.playArea.right.top, 
            ]),
            Line(symbols=[
                self.playArea.left.bottom, 
                self.playArea.middle.bottom, 
                self.playArea.right.bottom, 
            ]),
            Line(symbols=[
                self.playArea.left.top, 
                self.playArea.middle.center, 
                self.playArea.right.bottom, 
            ]),
            Line(symbols=[
                self.playArea.left.bottom, 
                self.playArea.middle.center, 
                self.playArea.right.top, 
            ])
        ]
    
    def getScore(self, coins):
        score = 0
        if(coins > 0):
            score = score + self.lines[0].getScore()
        if(coins > 1):
            score = score + self.lines[1].getScore()
            score = score + self.lines[2].getScore()
        if(coins > 2):
            score = score + self.lines[3].getScore()
            score = score + self.lines[4].getScore()
        
        return score
    
    def getDisplay(self, coins):
        CA3 = "🔴" if coins > 2 else "⭕"
        CA2 = "🔴" if coins > 1 else "⭕"
        CA1 = "🔴" if coins > 0 else "⭕"
        CB2 = "🔴" if coins > 1 else "⭕"
        CB3 = "🔴" if coins > 2 else "⭕"

        if(self.lines[0].getScore() > 0):
            if(coins > 0):
                CA1="🟢"
            else:
                CA1="🟡"

        if(self.lines[1].getScore() > 0):
            if(coins > 1):
                CA2="🟢"
            else:
                CA2="🟡"

        if(self.lines[2].getScore() > 0):
            if(coins > 1):
                CB2="🟢"
            else:
                CB2="🟡"

        if(self.lines[3].getScore() > 0):
            if(coins > 2):
                CA3="🟢"
            else:
                CA3="🟡"

        if(self.lines[4].getScore() > 0):
            if(coins > 2):
                CB3="🟢"
            else:
                CB3="🟡"


        return "\n".join([
        f"{CA3}3️⃣🔺🔺🔺3️⃣{CB3}",
        f"{CA2}2️⃣{self.lines[1]}2️⃣{CA2}",
        f"{CA1}1️⃣{self.lines[0]}1️⃣{CA1}",
        f"{CB2}2️⃣{self.lines[2]}2️⃣{CB2}",
        f"{CB3}3️⃣🔻🔻🔻3️⃣{CA3}"]
        )

    def __str__(self):
        return f"{self.lines[1]}\n{self.lines[0]}\n{self.lines[2]}"