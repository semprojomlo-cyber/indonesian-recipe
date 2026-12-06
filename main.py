"""The Indonesian Recipe entry for make.fun.

Running this program writes one concrete Indonesian recipe,
amounts and steps included, in one line into /output/entry.txt.
"""

import os

TEXT = "Rendang sapi: blend 8 shallots, 5 garlic cloves, 6 dried chillies, 3 cm galangal, 3 cm ginger, 2 cm turmeric and 4 candlenuts; fry the paste in oil until dark and fragrant, add 1 kg beef chunks, 800 ml coconut milk, 2 bruised lemongrass stalks, 4 kaffir lime leaves, 1 turmeric leaf and 2 tsp salt, then simmer uncovered on the lowest heat 3-4 hours, stirring now and then, until the sauce dries, the oil splits out and the meat is deep brown and tender — serve over hot rice with the patience it taught you."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
