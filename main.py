"""Sleepy Heart: one crooked latte heart from a drowsy owl."""
import os
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(BASE, "artwork.jpg")
OUT = "/output/entry.png"


def pour():
    os.makedirs("/output", exist_ok=True)
    with open(PICTURE, "rb") as src, open(OUT, "wb") as dst:
        shutil.copyfileobj(src, dst)


if __name__ == "__main__":
    pour()
