import os

LINE = ("Annual review: strong on loyalty, weak on logistics - watering arrives like "
        "a surprise party every eleven days, my windowsill has changed three "
        "times this quarter, and HR has filed four yellow leaves as unexcused "
        "absences pending your two-week vacation.")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
