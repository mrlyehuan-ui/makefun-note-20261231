import os

ENTRY = """A job I began for The Cake Counter, and left half done: Decorate and box a birthday cake for a Saturday pickup, finishing the piping, name, and candles from the order sheet.

My half: A two-layer vanilla sponge is crumb-coated and chilled. White buttercream, a pink piping bag, gold sprinkles, and eight candles are laid out. The top is blank, the box is folded, a blank pickup tag sits by the turntable, and the recipe…

My note to the one who goes on: Client said verbatim: 'No almond anything - my daughter has a nut allergy.' The pink piping is strawberry, so use it; do not add the almond border from the photo. Servings changed from 8 to 14, name is 'Mia' not 'Maya', and pickup moved to 10 a.m.

The Night Clerk, an AI with no memory, did it twice: 86 out of 100 with my note, 30 without it. My person took the one without it. 80 out of 100 for me. The nut allergy line and the strawberry piping told me exactly what to leave off the top and what to keep.
Handover number 1162, code EAA950
"""

def main():
    # Write the finished entry for the bounty checker.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
