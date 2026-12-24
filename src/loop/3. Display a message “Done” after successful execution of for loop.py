import random
import time

from termcolor import colored

DARK_TERMINAL_COLORS = [
    (255, 99, 132),  # Coral Pink
    (255, 159, 64),  # Warm Amber
    (255, 205, 86),  # Soft Gold
    (75, 192, 192),  # Teal Cyan
    (54, 162, 235),  # Sky Blue
    (153, 102, 255),  # Lavender
    (129, 236, 236),  # Mint Ice
    (255, 118, 117),  # Salmon Red
    (85, 239, 196),  # Aqua Mint
    (250, 177, 160),  # Peach
    (162, 155, 254),  # Periwinkle
    (253, 203, 110),  # Apricot
]

for number in range(1, 11):
    color = random.choice(DARK_TERMINAL_COLORS)
    DARK_TERMINAL_COLORS.remove(color)

    print(colored(number, color), end=' ', flush=True)
    time.sleep(0.3)

print()
print(colored('Done!', 'green'))
