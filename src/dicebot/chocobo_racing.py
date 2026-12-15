# Based on the Horse Racing Dice Game
from dataclasses import dataclass
import random
from fractions import Fraction

@dataclass
class Bird():
    id: int
    steps_needed: int
    payout: int
    steps_taken: int = 0
    rounds_to_win: int = -1

    def step(self):
        self.steps_taken = self.steps_taken+1
    
    def is_winner(self):
        return self.steps_taken > self.steps_needed

@dataclass
class Race():
    scratches: list[Bird]
    winners: list[Bird]

def get_race()->dict[str, Bird]:
    BASE_MULTI = 50
    SCRATCH = random.choice([0, 1, 2, 3, 4, 5])


    birds: dict[int, Bird] = {
         2: Bird(1,   2, BASE_MULTI*6),
         3: Bird(2,   4, BASE_MULTI*5),
         4: Bird(3,   6, BASE_MULTI*4),
         5: Bird(4,   8, BASE_MULTI*3),
         6: Bird(5,  10, BASE_MULTI*2),
         7: Bird(6,  12, BASE_MULTI*1),
         8: Bird(7,  10, BASE_MULTI*2),
         9: Bird(8,   8, BASE_MULTI*3),
        10: Bird(9,  6, BASE_MULTI*4),
        11: Bird(10,  4, BASE_MULTI*5),
        12: Bird(11,  2, BASE_MULTI*6),
    }

    scratches = []
    for i in range(SCRATCH):
        x = random.choice(list(birds.keys()))
        scratches.append(birds[x])
        del birds[x]

    winners: list[Bird] = []
    rounds = 0
    while(len(birds) > 0):
        roll = random.randint(1,6) + random.randint(1, 6)
        bird = birds.get(roll, None)
        if bird is not None:
            bird.step()
            if(bird.is_winner()):
                bird.rounds_to_win = rounds
                winners.append(bird)
                del birds[roll]
        rounds = rounds + 1

    return Race(
        scratches=scratches,
        winners=winners
    )

def print_race(race: Race):
    results = []
    for i, bird in enumerate(race.winners):
        results.append(f"Place {i+1:>2}. Bird #{bird.id:<2}\tTime: {bird.rounds_to_win}s")
    results.append("")
    for bird in race.scratches:
        reason = random.choice(["DSQ", "DNF", "DNF", "DNF", "DNR", "DNS"])
        results.append(f"{reason}\t Bird #{bird.id:<2}\tREFUND")
    
    results.append("")
    bird = race.winners[0]
    odds = Fraction(bird.steps_needed, 36)
    results.append(f"**WINNER**  Bird #{bird.id:<2}\tTime: {bird.rounds_to_win}s\tChances: {odds.denominator:>3}:{odds.numerator:<3}\tPayout: {bird.payout}x")

    bird = race.winners[1]
    odds = Fraction(bird.steps_needed, 36)
    results.append(f"**SECOND**  Bird #{bird.id:<2}\tTime: {bird.rounds_to_win:<2}s\tChances: {odds.denominator:>3}:{odds.numerator*2:<3}\tPayout: {int(bird.payout/2)}x")
    return "\n".join(results)