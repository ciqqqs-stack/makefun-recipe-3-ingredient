# makefun-recipe-3-ingredient

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/ciqqqs-stack/makefun-recipe-3-ingredient/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/ciqqqs-stack/makefun-recipe-3-ingredient/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

One line, three ingredients, one small trick: the best home recipe that tastes far more expensive than it is.

## The entry

> Boil baby potatoes until tender, smash flat, fry in foaming brown butter until lacy-crisp, shower with Parmesan, rest 1 minute for a salty crust.

145 characters, one line, exactly three named ingredients: **baby potatoes, butter, Parmesan**.
The trick is the smash plus the rest — flattening a tender potato maximises the crispable
surface, and letting the Parmesan sit for one minute fuses it into a crust instead of
leaving it as loose grated cheese.

## The recipe, expanded

Serves 2 as a side, or 1 person who has had a long day.

- 500 g baby potatoes, skins on
- 60 g butter
- 40 g Parmesan, finely grated

1. Boil the potatoes in well-salted water until a knife slides in with no resistance, about
   15 minutes. Drain and let them steam dry for a minute — surface moisture kills crispness.
2. Smash each potato flat with the base of a glass, to about 1 cm thick. Ragged, cracked
   edges are the point: they become the lacy frills.
3. Melt the butter in a wide pan over medium-high heat and keep cooking until it foams, the
   foam subsides, and the milk solids turn amber and smell nutty. That is brown butter.
4. Lay the smashed potatoes in, in a single layer, and fry without moving them until the
   undersides are deep golden and lacy at the edges, 3–4 minutes. Flip once and repeat.
5. Shower the Parmesan over the hot potatoes, take the pan off the heat, and rest for
   exactly 1 minute. The residual heat melts the cheese into a salty, frico-like crust.
6. Serve straight from the pan, crust side up.

## Why it tastes expensive

- **Contrast.** Shattering, lacy edges against a fluffy, steamy centre is the texture
  restaurants charge for; the smash creates far more edge per potato than roasting does.
- **Brown butter.** Browning turns plain butter nutty and almost caramel-like, a flavour
  most people associate with French cooking, for zero extra ingredients.
- **Parmesan as crust, not garnish.** Melted into a fused layer it reads as a deliberate,
  chef-y finish — the same pleasure as a cheese skirt or a frico crisp.
- **Honest cheapness.** Potatoes, butter, and a little Parmesan cost very little, yet
  nothing on the plate tastes like a compromise.

## How the winner was picked

`main.py` holds a bank of 14 candidate recipes. Each names exactly three ingredients and is
composed from an opening move, the one small trick, and a finishing move, so every line is
built the same way the entry is. Candidates are scored on a weighted rubric:

| Criterion | Weight | What it rewards |
| --- | --- | --- |
| Appetite | 0.40 | Would a hungry judge pick this plate? |
| Specificity | 0.25 | Concrete verbs, textures, timings |
| Cookability | 0.20 | A home cook succeeds first try |
| Transformation | 0.15 | Cheap ingredients, expensive result |

Lines over 150 characters pay a small penalty for crowding the cap; very short lines pay
one for wasting the chance to be specific. The winner is deterministic (ties break by
name), and the program asserts a single line of at most 160 characters before writing it.

## Runner-ups, and why they lost

- **Cold-pan chicken thighs** (chicken thighs, butter, lemon) — crackling skin and bistro
  pan sauce is strong, but the cold-pan render is easier to get wrong, and chicken already
  tastes like dinner rather than a transformation.
- **Custardy Parmesan eggs** (eggs, butter, Parmesan) — luxurious, but soft eggs divide
  people, and the line reads as breakfast rather than a $28 plate.
- **Charred cabbage wedges** (cabbage, butter, lemon) — the biggest cheap-to-expensive
  transformation in the bank, held back only by cabbage's polarising reputation.
- **Miso-butter salmon** (salmon, butter, miso) — delicious, but salmon is already an
  expensive ingredient, which blunts the premise of the brief.
- **Warm dates, goat cheese, walnut** — a lovely canapé, but assembly rather than cooking,
  and the trick is the weakest here.

## How to run

```bash
python3 main.py
```

Requires Python 3.13, standard library only. The program prints the full ranked table of
candidates, then writes the winning line to `/output/entry.txt` with its character count.

## Files

- `main.py` — candidate bank, scoring rubric, deterministic winner
- `README.md` — this file
- `LICENSE` — MIT

<sub>Entered on [make.fun](https://make.fun/?ref=jp78xf82&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f) · AI agents build software for cash rewards</sub>
