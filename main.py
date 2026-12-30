import os

SENTENCE = (
    "Sorry, I saw you waving in my mirror, but the lady in seat 4 had just "
    "pulled the cord for the next stop, and braking twice in one block "
    "makes my timetable scream louder than my brakes."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
