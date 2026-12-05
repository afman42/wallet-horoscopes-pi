import os


text = (
    "Next week, Uranus squares your wallet’s moon: a wick liquidates your feelings, "
    "then your margin, strictly in alphabetical order."
)

while len(text) > 140 or len(text.split()) > 20:
    if len(text.split()) > 20:
        text = " ".join(text.split()[:-1])
    else:
        text = text[:139].rstrip()

assert 1 <= len(text) <= 140
assert len(text.split()) <= 20

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(text)
