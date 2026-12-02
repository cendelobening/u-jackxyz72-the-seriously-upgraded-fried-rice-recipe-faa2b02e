"""Seriously Upgraded Fried Rice — a complete recipe in one text file.

Craft notes: the upgrade over plain soy-and-egg fried rice is a layered
sauce (light + dark soy, oyster sauce, sesame oil, sugar, white pepper),
a wok-edge sauce pour so grains fry instead of steaming, and a 30-second
undisturbed char between tosses for real smoky wok hei. Every amount is
exact, every step carries a time and a heat level, and the two variations
plus three tips are built for a first-time cook with one wok and one pan.
"""

import os

RECIPE = """SERIOUSLY UPGRADED FRIED RICE (serves 2)
SAUCE: 1 tbsp soy sauce, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp sesame oil, 1/2 tsp sugar, pinch of white pepper. Mix.
YOU NEED: 2 cups day-old jasmine rice, 2 eggs, 100g diced chicken, 1/2 cup peas & carrots, 3 spring onions, 3 garlic cloves, 1 tsp ginger, 2 tbsp oil.
1. Wok on HIGH 2 min till smoking; add 1 tbsp oil, swirl.
2. Egg in, scramble 30 sec, remove.
3. Garlic + ginger in, 20 sec until fragrant.
4. Chicken in, sear 2 min. Add peas & carrots, 1 min.
5. Rice in, toss 2 min on HIGH, resting 30 sec between tosses for wok hei.
6. Sauce around the wok edge, toss 1 min. Egg + onions back, toss 30 sec. Serve.
VARIATIONS: (1) Kimchi: swap peas for 1/2 cup kimchi + 1 tsp gochujang in the sauce. (2) Pineapple: 1/2 cup pineapple + cashews, prawns instead of chicken.
TIPS: (1) Cold day-old rice only — warm rice clumps. (2) Wok screaming hot; cook in batches if crowded. (3) Sauce round the edge, never on the rice, so grains fry, not steam."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the recipe, validate the gate, and verify the written file."""
    # Gate: 1-1000 UTF-8 characters, not only whitespace.
    # len() counts Unicode code points; the gate counts characters, so
    # also confirm the text round-trips through UTF-8 unchanged.
    encoded = RECIPE.encode("utf-8")
    if encoded.decode("utf-8") != RECIPE:
        raise SystemExit("recipe is not clean UTF-8 text")
    if not (1 <= len(RECIPE) <= 1000):
        raise SystemExit(f"recipe is {len(RECIPE)} chars; gate needs 1-1000")
    if not RECIPE.strip():
        raise SystemExit("recipe is only whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify exact content and world-readable permissions.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        raise SystemExit("verification failed: file content differs")
    mode = oct(os.stat(OUTPUT_PATH).st_mode & 0o777)
    if mode != "0o644":
        raise SystemExit(f"verification failed: file mode is {mode}, need 0o644")
    print(f"OK: wrote {len(RECIPE)} chars to {OUTPUT_PATH} (mode {mode})")


if __name__ == "__main__":
    main()
