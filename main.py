"""The Best Advice I Ever Got — entry for make.fun.

Writes one sentence to /output/entry.txt.
"""
import os

# The advice: grandmother's warning about "quick and easy" recipes — the best things, and the best people, take time.
TEXT = "My grandmother said: never trust a recipe that starts with 'quick and easy' — the best things take time, and so do the people worth cooking for."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
