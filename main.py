"""Write this bounty's invented tiny holiday to /output/entry.txt."""
import os

HOLIDAY = "Crooked Shelf Day: walk past your bookshelf once, let one book fall on its own, and read that one tonight. You do not get to choose."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(HOLIDAY + "\n")
