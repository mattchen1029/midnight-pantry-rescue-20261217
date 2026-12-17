import os

CARD = """MIDNIGHT TUNA-CHILI SPAGHETTI (serves 1, 12 minutes)
Ingredients: 90g spaghetti; 1 small tin tuna in oil (80g), undrained; 2 garlic cloves, sliced; 1 tsp chili flakes; 1 tbsp soy sauce; 1 tsp sugar; juice of 1/2 lemon or 1 tsp vinegar; 3 tbsp frozen peas; black pepper.
1. Boil spaghetti in well-salted water; add peas for the final 2 minutes. Save 150ml pasta water before draining.
2. Meanwhile, warm the tuna oil on medium-low. Fry garlic and chili 60-90 seconds until pale gold, never brown.
3. Add tuna, soy sauce and sugar. Break into flakes; cook 1 minute until glossy.
4. Add drained pasta and peas with 80ml pasta water. Toss hard over the heat 60 seconds, splashing in more until the sauce clings like silk, not soup.
5. Off the heat, add lemon and plenty of pepper. It should taste salty, hot, bright.
Pro tip: starchy water plus tuna oil is the sauce - toss a full minute and it emulsifies; no cream needed. Eat from the pan."""


def main():
    assert 600 <= len(CARD) <= 1000, len(CARD)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
