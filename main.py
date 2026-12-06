# Rawon Daging Sapi — Surabaya black beef soup.
#
# make.fun bounty entry: "One Perfect Dish: The Indonesian Recipe Bounty".
# Writes one concrete Indonesian recipe to /output/entry.txt.
# Deterministic, self-contained, stdlib only, no network, no secrets.

import os

RECIPE = """RAWON DAGING SAPI — Surabaya black beef soup (serves 4)

Keluak turns the broth black as midnight, earthy and deep, the beef falling apart.

Ingredients: 500 g beef shank, cubed; 4 keluak, flesh scooped; 6 shallots; 4 garlic; 3 candlenuts; 1 tsp coriander; 1/2 tsp turmeric; 2 cm galangal; 2 lemongrass stalks; 3 kaffir lime leaves; 2 bay leaves; 1.5 L water; salt, sugar, oil. Serve with sprouts, salted egg, sambal, shallots, crackers, rice.

1. Soak keluak 10 minutes in hot water, then pound with shallots, garlic, candlenuts, coriander and turmeric to a dark paste.
2. Fry the paste in 3 tbsp hot oil over medium heat 5 minutes, until fragrant and the oil turns black.
3. Add beef, galangal, lemongrass, lime and bay leaves; stir 2 minutes to coat.
4. Add water, boil, simmer covered on low 90 minutes until the beef yields to a fork; season with 1 tsp salt, 1/2 tsp sugar.
5. Ladle over rice with sprouts, salted egg, sambal, shallots and crackers — inky, fragrant, made for seconds."""

# The gate scores /output/entry.txt on one rule: UTF-8 text of 1 to 1000
# characters, not only white space. Refuse to write an entry that cannot pass.
if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
    raise SystemExit(f"recipe is {len(RECIPE)} chars, outside the 1-1000 gate")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)

print(f"wrote /output/entry.txt ({len(RECIPE)} chars)")
