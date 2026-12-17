import os

RECIPE = """Libre-Inspired Kitchen Perfume (original, 10.00 g)

Top: lavender oil 0.35 g, mandarin oil 0.25 g, blackcurrant bud 0.05 g, petitgrain oil 0.15 g.
Heart: lavender oil 0.15 g, orange blossom 0.30 g, jasmine 0.15 g.
Base: musk accord 0.25 g, vanilla 0.20 g, cedar oil 0.10 g, ambergris accord 0.05 g.
Perfumer's alcohol 8.00 g. Total 10.00 g.

Bright citrus-blackcurrant over lavender, white flowers, then warm musk-vanilla.
Mix: on a 0.01 g scale, weigh base, heart, then top into a clean glass bottle (lavender once: 0.50 g total). Add alcohol, cap, shake 30 seconds.
Macerate: dark cupboard 14 days, shake daily week one, rest 2 days; decant clear top into a 10 ml spray bottle, leaving sediment behind.

Patch test: one drop on inner elbow; wait 24 hours; do not use if red, itchy or sore.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
