import os

ENTRY = """Seven-day desk break (4 min/day max, no equipment). Do at 10:30 or after 2 hours sitting; sit or stand, move gently, never force, stop if pain or dizziness. Daily frame, same every day: look 6 metres away 20s; sit tall, feet flat, shoulders down; finish 4 breaths, in 4 counts, out 6.
Day 1 Neck: chin tucks 5x5s; ear toward shoulder 20s/side; shoulder rolls 8 backward.
Day 2 Shoulders/posture: squeeze shoulder blades 6x5s; cross-arm stretch 20s/side; arms wide, thumbs back, 20s.
Day 3 Wrists: palms together fingers up, press gently 20s; fingers down 20s; spread fingers wide 10x, shake hands 10s.
Day 4 Back: seated cat-cow (round, then arch back) 6 slow; side bend 20s/side; walk in place 40s.
Day 5 Hips/legs: march in place 40s; seated knee lifts 8/side; calf raises holding desk edge 12 slow.
Day 6 Eyes/posture: look 6 metres away 20s x3; blink slowly 10x; chin tucks 5x5s, feet flat.
Day 7 Full reset: ear toward shoulder 15s/side; shoulder rolls 8; seated twist 20s/side; walk 60s.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
