"""KidsLab Solar System Quiz - a trip around the Sun."""
import random
from dataclasses import dataclass

@dataclass
class Planet:
    name: str
    order: int          # position from the Sun
    moons: int
    fact: str

PLANETS = [
    Planet("Mercury", 1, 0, "The smallest planet and closest to the Sun."),
    Planet("Venus", 2, 0, "The hottest planet, wrapped in thick clouds."),
    Planet("Earth", 3, 1, "Our home - the only planet with known life."),
    Planet("Mars", 4, 2, "The red planet, coloured by rusty dust."),
    Planet("Jupiter", 5, 95, "The biggest planet; its Great Red Spot is a giant storm."),
    Planet("Saturn", 6, 146, "Famous for its beautiful rings of ice and rock."),
    Planet("Uranus", 7, 28, "It rolls around the Sun tilted on its side."),
    Planet("Neptune", 8, 16, "The windiest planet, farthest from the Sun."),
]

def by_order():
    return sorted(PLANETS, key=lambda p: p.order)

def most_moons():
    return max(PLANETS, key=lambda p: p.moons)

def neighbours(name):
    planet = next(p for p in PLANETS if p.name == name)
    before = next((p.name for p in PLANETS if p.order == planet.order - 1), "the Sun")
    after = next((p.name for p in PLANETS if p.order == planet.order + 1), "deep space")
    return before, after

def make_quiz(seed=11):
    rng = random.Random(seed)
    questions = []
    for planet in rng.sample(PLANETS, 4):
        questions.append((f"Which planet is number {planet.order} from the Sun?",
                          planet.name))
    questions.append(("Which planet has the most moons?", most_moons().name))
    questions.append(("Which planet do we live on?", "Earth"))
    return questions

def main():
    print("=== KidsLab Solar System Quiz ===")
    print("The eight planets, in order from the Sun:")
    for planet in by_order():
        print(f"  {planet.order}. {planet.name:<8} moons: {planet.moons:<4} {planet.fact}")
    print(f"\nMoon champion: {most_moons().name} with {most_moons().moons} moons.")
    before, after = neighbours("Earth")
    print(f"Earth's neighbours: {before} on one side, {after} on the other.")
    print("\n--- Space Quiz (simulated learner) ---")
    score = 0
    for i, (question, answer) in enumerate(make_quiz(), 1):
        guess = answer if i % 3 else "Pluto"  # one playful slip
        ok = guess == answer
        score += ok
        print(f"Q{i}: {question}")
        print(f"    Learner: {guess} -> {'Correct!' if ok else 'Answer: ' + answer}")
    print(f"\nFinal score: {score}/6 - {'Space explorer!' if score >= 5 else 'Keep exploring!'}")

def extra_practice():
    """Mnemonic, planet groups and moon totals."""
    print("\n--- Extra Practice ---")
    print("Remember the order: My Very Excellent Mother Just Served Us Noodles")
    print("  (Mercury Venus Earth Mars Jupiter Saturn Uranus Neptune)")
    rocky = [p.name for p in PLANETS if p.order <= 4]
    giants = [p.name for p in PLANETS if p.order > 4]
    print("Rocky planets:", ", ".join(rocky))
    print("Giant planets:", ", ".join(giants))
    total_moons = sum(p.moons for p in PLANETS)
    print(f"Total known moons listed here: {total_moons}")
    without_moons = [p.name for p in PLANETS if p.moons == 0]
    print("Planets with no moons:", ", ".join(without_moons))
    print("Quiz (answers shown):")
    print("  Q: Which planet is called the red planet? Answer: Mars")
    print("  Q: Which planet has famous rings? Answer: Saturn")

if __name__ == "__main__":
    main()
    extra_practice()
