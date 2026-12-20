import os

LINE = "Don't tell Danny his meatloaf needed salt, just bring hot sauce Sunday. Wait - why did Danny reply 'thanks, Mom'??"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
