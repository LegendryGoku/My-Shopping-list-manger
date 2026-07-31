# ── FILE HANDLING — Shopping List ─────────────────────────────────────────────
# Topics: open() | file modes r/w | write() | read() | close()

import os


# ── PART 1: Create and write the shopping list ────────────────────────────────
# 'w' mode creates the file if it does not exist.
# If the file already exists, 'w' erases the old content.
file = open("shopping-list.txt", "w")
file.write("Shopping List\n")
file.write("-------------\n")
file.write("1. Milk\n")
file.write("2. Bread\n")
file.write("3. Eggs\n")
file.close()                           # Always close the file after writing.
print("Shopping list saved to shopping-list.txt!")


# ── PART 2: Read the file ─────────────────────────────────────────────────────
# 'r' mode opens the file for reading.
# read() returns the entire file as one string.
file = open("shopping-list.txt", "r")
content = file.read()
print("\n=== Shopping List ===")
print(content)
file.close()


# ── PART 3: Open the file in the default text editor ──────────────────────────
# os.startfile() opens the file using the program associated with .txt files.
print("Opening shopping-list.txt...")
os.startfile("shopping-list.txt")