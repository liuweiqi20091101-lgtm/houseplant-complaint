import os
line = "Day 7 without water: I've started photosynthesizing your excuses, and honestly, they're the driest thing in this house."
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(line)
except OSError:
    pass
print(line)
