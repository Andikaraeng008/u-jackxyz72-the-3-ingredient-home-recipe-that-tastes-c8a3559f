import os

# One line, at most 160 characters, per the official gate.
TEXT = "Potatoes, smoked mackerel, lemon: crush hot potatoes, fold in flakes, char lemon cut-side down and squeeze last for bright, salty richness."

assert 1 <= len(TEXT) <= 160
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
