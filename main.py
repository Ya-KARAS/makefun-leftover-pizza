#!/usr/bin/env python3
"""Writes the entry sentence to /output/entry.txt."""

SENTENCE = "Day three in the fridge: the broccoli got eaten first, and I am beginning to take it personally."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
