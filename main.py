import os

ENTRY = "\"Just ask for what you want.\" I asked my three-year-old for the remote. She's my landlord now; rent's due in grapes."

assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
