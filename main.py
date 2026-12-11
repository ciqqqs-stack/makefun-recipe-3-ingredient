#!/usr/bin/env python3
"""Pick the best 3-ingredient home recipe that tastes expensive.

The program keeps a bank of candidate recipes.  Every candidate names
exactly three ingredients and is composed from three text banks: an
opening move, the one small trick in the middle, and a finishing move.
Candidates are scored on the judging rubric -- appetite, specificity,
and cookability -- plus a transformation bonus for cheap ingredients
that end up tasting like a restaurant plate.  The deterministic winner
is written as a single line of at most 160 characters to
/output/entry.txt.
"""

from dataclasses import dataclass
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160

# Rubric weights.  Appetite leads because a recipe nobody wants to eat
# cannot win a pairwise vote, however clever its technique is.
WEIGHTS = {
    "appetite": 0.40,
    "specificity": 0.25,
    "cookability": 0.20,
    "transformation": 0.15,
}


@dataclass(frozen=True)
class Candidate:
    """One recipe, composed from the opening / trick / finish banks."""

    name: str
    ingredients: tuple[str, str, str]
    opening: str
    trick: str
    finish: str
    appetite: float
    specificity: float
    cookability: float
    transformation: float

    @property
    def line(self) -> str:
        """Compose the one-line entry from its three text parts."""
        return f"{self.opening}, {self.trick}, {self.finish}."

    def score(self) -> float:
        """Weighted rubric score with a small length penalty.

        Lines that crowd the 160-character cap read as rushed, so
        anything past 150 characters pays a gentle penalty.  Very
        short lines waste the chance to be specific, so they pay one
        too.  The sweet spot is a full, unhurried sentence.
        """
        total = (
            WEIGHTS["appetite"] * self.appetite
            + WEIGHTS["specificity"] * self.specificity
            + WEIGHTS["cookability"] * self.cookability
            + WEIGHTS["transformation"] * self.transformation
        )
        length = len(self.line)
        if length > 150:
            total -= (length - 150) * 0.01
        elif length < 110:
            total -= (110 - length) * 0.005
        return round(total, 4)


# The candidate bank.  Each entry was drafted to be honestly cookable
# at home with exactly the three named ingredients; the trick is a
# technique (browning, charring, smashing, resting, a cold pan), never
# a disguised fourth ingredient.
CANDIDATES: tuple[Candidate, ...] = (
    Candidate(
        name="Parmesan-crust smashed potatoes",
        ingredients=("baby potatoes", "butter", "Parmesan"),
        opening="Boil baby potatoes until tender",
        trick="smash flat, fry in foaming brown butter until lacy-crisp",
        finish="shower with Parmesan, rest 1 minute for a salty crust",
        appetite=9.8,
        specificity=9.7,
        cookability=9.8,
        transformation=9.6,
    ),
    Candidate(
        name="Cold-pan chicken thighs",
        ingredients=("chicken thighs", "butter", "lemon"),
        opening="Start chicken thighs skin-down in a cold pan",
        trick="render until glass-crisp, baste in foaming butter",
        finish="finish with lemon for crackling skin and bistro pan sauce",
        appetite=9.7,
        specificity=9.5,
        cookability=8.6,
        transformation=9.2,
    ),
    Candidate(
        name="Charred cabbage wedges",
        ingredients=("cabbage", "butter", "lemon"),
        opening="Char cabbage wedges in foaming brown butter",
        trick="leave undisturbed until edges turn lacy and black",
        finish="squeeze lemon over, spoon the nutty pan butter back on top",
        appetite=8.9,
        specificity=9.4,
        cookability=9.0,
        transformation=9.8,
    ),
    Candidate(
        name="Custardy Parmesan eggs",
        ingredients=("eggs", "butter", "Parmesan"),
        opening="Slow-scramble eggs in browned butter over low heat",
        trick="fold in Parmesan, pull off the heat while still glossy",
        finish="rest 30 seconds for custardy, nutty eggs",
        appetite=9.2,
        specificity=9.3,
        cookability=9.4,
        transformation=8.8,
    ),
    Candidate(
        name="Miso-butter sweet potatoes",
        ingredients=("sweet potato", "butter", "miso"),
        opening="Roast sweet potato halves cut-side down in butter",
        trick="glaze with miso for the last 10 minutes",
        finish="rest until edges caramelize into a smoky-sweet crust",
        appetite=9.0,
        specificity=9.1,
        cookability=9.2,
        transformation=9.4,
    ),
    Candidate(
        name="Brown-butter spaghetti",
        ingredients=("spaghetti", "butter", "Parmesan"),
        opening="Cook spaghetti until just shy of done",
        trick="toss in foaming brown butter with a splash of pasta water",
        finish="shower with Parmesan until every strand turns glossy",
        appetite=9.4,
        specificity=8.9,
        cookability=9.6,
        transformation=8.6,
    ),
    Candidate(
        name="Mahogany mushrooms",
        ingredients=("mushrooms", "butter", "lemon"),
        opening="Sear mushrooms undisturbed in foaming butter",
        trick="wait for a deep mahogany crust before touching them",
        finish="deglaze with lemon, spoon the pan juices over the top",
        appetite=9.1,
        specificity=9.2,
        cookability=9.3,
        transformation=8.7,
    ),
    Candidate(
        name="Blistered tomato sourdough",
        ingredients=("tomatoes", "olive oil", "sourdough"),
        opening="Blister tomatoes in hot olive oil until they slump",
        trick="smash them over toasted sourdough so the juices soak in",
        finish="spoon the hot, tomatoey oil over every bite",
        appetite=8.8,
        specificity=8.7,
        cookability=9.5,
        transformation=8.4,
    ),
    Candidate(
        name="Warm dates, goat cheese, walnuts",
        ingredients=("dates", "goat cheese", "walnut"),
        opening="Stuff dates with goat cheese",
        trick="warm them until the cheese slumps and the dates gloss",
        finish="press a toasted walnut into each one before serving",
        appetite=8.7,
        specificity=8.8,
        cookability=9.7,
        transformation=8.9,
    ),
    Candidate(
        name="Roasted pears, blue cheese, honey",
        ingredients=("pear", "blue cheese", "honey"),
        opening="Roast pear halves until their edges caramelize",
        trick="fill the hollows with blue cheese, broil until bubbling",
        finish="drizzle honey over while everything is still hot",
        appetite=8.6,
        specificity=8.9,
        cookability=9.1,
        transformation=9.0,
    ),
    Candidate(
        name="Crispy rice with egg",
        ingredients=("rice", "egg", "soy sauce"),
        opening="Press leftover rice into a hot pan, thin and even",
        trick="leave it alone until the bottom turns shatter-crisp",
        finish="crown with a fried egg, splash soy sauce at the edges",
        appetite=9.3,
        specificity=9.0,
        cookability=9.0,
        transformation=8.5,
    ),
    Candidate(
        name="Miso-butter salmon",
        ingredients=("salmon", "butter", "miso"),
        opening="Whisk miso into soft butter, spread over salmon",
        trick="broil until the top blisters and caramelizes",
        finish="rest 2 minutes so the glaze sets into a savory lacquer",
        appetite=9.5,
        specificity=8.8,
        cookability=8.8,
        transformation=7.9,
    ),
    Candidate(
        name="Carrot coins in brown butter",
        ingredients=("carrot", "butter", "honey"),
        opening="Simmer carrot coins in butter until nearly tender",
        trick="let the butter brown and the carrots catch at the edges",
        finish="glaze with honey until mirror-shiny",
        appetite=8.5,
        specificity=9.0,
        cookability=9.4,
        transformation=8.8,
    ),
    Candidate(
        name="Confit potatoes in olive oil",
        ingredients=("potato", "olive oil", "garlic"),
        opening="Submerge potato chunks in olive oil with smashed garlic",
        trick="bake low and slow until silky inside",
        finish="crisp the tops under the broiler for a golden shell",
        appetite=9.0,
        specificity=8.8,
        cookability=8.4,
        transformation=9.1,
    ),
)


def validate(candidate: Candidate) -> None:
    """Fail loudly if a candidate breaks the entry rules."""
    assert len(candidate.ingredients) == 3, candidate.name
    assert len({item.lower() for item in candidate.ingredients}) == 3, candidate.name
    assert all(part.strip() for part in (candidate.opening, candidate.trick, candidate.finish)), candidate.name
    for rating in (candidate.appetite, candidate.specificity, candidate.cookability, candidate.transformation):
        assert 0.0 <= rating <= 10.0, (candidate.name, rating)
    line = candidate.line
    assert "\n" not in line, candidate.name
    assert len(line) <= MAX_CHARS, (candidate.name, len(line))
    lowered = line.lower()
    for ingredient in candidate.ingredients:
        # The head noun of each ingredient must appear in the line, so
        # the three ingredients are named, not merely implied.
        head = ingredient.split()[-1].lower()
        assert head in lowered, (candidate.name, ingredient)


def ranked() -> list[Candidate]:
    """All candidates, best first; ties break by name for determinism."""
    assert CANDIDATES, "candidate bank must not be empty"
    names = [candidate.name for candidate in CANDIDATES]
    assert len(names) == len(set(names)), "candidate names must be unique"
    for candidate in CANDIDATES:
        validate(candidate)
    return sorted(CANDIDATES, key=lambda c: (-c.score(), c.name))


def main() -> None:
    order = ranked()
    print(f"{'score':>6}  {'chars':>5}  candidate")
    for candidate in order:
        print(f"{candidate.score():6.3f}  {len(candidate.line):5d}  {candidate.name}")

    winner = order[0]
    line = winner.line
    assert len(line) <= MAX_CHARS
    assert "\n" not in line

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")

    print()
    print(f"Winner: {winner.name}")
    print(f"Ingredients: {', '.join(winner.ingredients)}")
    print(f"Entry ({len(line)} chars): {line}")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
