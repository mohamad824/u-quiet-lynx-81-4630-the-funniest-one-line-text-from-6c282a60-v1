import os

LINE = "my bowl has food around the edges but the middle's empty so i'm dying. wake up. also threw up in your left shoe, sorry"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
