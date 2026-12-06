import os

RECIPE = """Telur Balado - Minang eggs in chili

6 eggs, boiled 8 min, peeled and lightly scored with a fork.
4 large red chilies, 6 shallots, 3 garlic cloves, 1 tomato: blend to a rough paste.
1 salam leaf, 1 tsp palm sugar, 1/2 tsp salt, 4 tbsp coconut oil.

Fry the eggs in 2 tbsp oil over medium-high heat until blistered and slightly golden, about 3 min, then set aside. In the same pan, fry the paste with the salam leaf over medium heat for 8-10 min, stirring often, until it darkens and the oil separates - that, not the clock, is when it is done. Stir in palm sugar and salt; taste: sharp first, sweet after. Return the eggs, spoon sambal over each, and cook 2 min more. Serve with warm rice.

Glossy, deep red sambal, blistered eggs, and a kitchen that smells like fried chilies."""
assert 1 <= len(RECIPE) <= 1000, "the gate allows 1 to 1000 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(RECIPE)
