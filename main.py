import os

TEXT = """Iced Matcha Latte (350 g glass)
Weigh: 4 g ceremonial matcha, 60 g water at 75°C, 12 g honey or sugar syrup, 180 g cold whole milk, 90 g ice.
1) Sift matcha into a bowl; add 20 g of the water, whisk to a smooth paste.
2) Add remaining 40 g water; whisk in a fast W motion 20 seconds until foamy.
3) Stir sweetener into milk; pour over ice, then float matcha slowly over the back of a spoon.
Tip: 75°C, never boiling — hotter water turns matcha bitter; 4 g to 240 g liquid keeps it vivid, not grassy."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
