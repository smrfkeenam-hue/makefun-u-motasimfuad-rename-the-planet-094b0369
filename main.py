import os

ENTRY = "Mercury is now The Intern \u2014 smallest planet, closest to the boss, a year in 88 days, and nobody remembers its name."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
