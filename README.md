# Python File I/O Practice Projects

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

A collection of hands-on Python exercises focused on **file reading, writing, and manipulation** — core skills every Python developer needs.

---

## Repository Structure

```
C:/python/
├── myfile.txt          # Simple greeting file — read/write basics
├── file.txt            # "Twinkle Twinkle" — multi-line text reading
├── file2.txt           # Fill-in-the-blank sentences — string replacement
├── file3.txt           # Lorem ipsum block — search & pattern matching
├── hiscore.txt         # Single integer — game high-score persistence
├── .gitignore          # Excludes venvs, __pycache__, .env, OS files
└── tables/
    ├── table_1.txt     # Multiplication table for 1  (1×1 … 1×10)
    ├── table_2.txt     # Multiplication table for 2  (2×1 … 2×10)
    │   …
    └── table_20.txt    # Multiplication table for 20 (20×1 … 20×10)
```

---

## What Each File Demonstrates

### Text Files (`*.txt`)

| File | Contents | Skills Practiced |
|------|----------|-----------------|
| `myfile.txt` | `"Hello How are you"` | Opening, reading, and writing a file |
| `file.txt` | Nursery rhyme (multi-line) | Reading entire files, iterating over lines |
| `file2.txt` | Sentences with `######` placeholders | String `replace()`, find-and-substitute |
| `file3.txt` | Lorem ipsum paragraph | Keyword search (`"python"`), word counting |
| `hiscore.txt` | A single integer (e.g. `78`) | Reading/writing numbers, score persistence |

### Multiplication Tables (`tables/`)

Twenty pre-generated text files, one per multiplier (1–20).  
Each file lists ten products in the format:

```
N X 1 = N
N X 2 = 2N
…
N X 10 = 10N
```

These are typically produced by a Python script that loops over multipliers, formats each line with an f-string, and writes the result to a numbered file.

---

## Key Python Concepts Covered

- **`open()` / `with` statements** — safe file handling that closes files automatically
- **Read modes** (`r`, `rb`) vs **write modes** (`w`, `a`) vs **read-write** (`r+`)
- **`read()`**, **`readline()`**, **`readlines()`** — three ways to consume file content
- **`write()`** and **`writelines()`** — producing output files
- **String formatting** with f-strings for table generation
- **Integer ↔ string conversion** for persisting numeric data (scores)
- **Looping + file generation** — creating 20 files from a single script

---

## Sample Scripts

### Generate all multiplication tables

```python
for n in range(1, 21):
    with open(f"tables/table_{n}.txt", "w") as f:
        for i in range(1, 11):
            f.write(f"{n} X {i} = {n * i}\n")
```

### Update the hi-score

```python
def update_hiscore(new_score, path="hiscore.txt"):
    with open(path, "r") as f:
        current = int(f.read().strip())
    if new_score > current:
        with open(path, "w") as f:
            f.write(str(new_score))
        print(f"New high score: {new_score}!")
    else:
        print(f"Score {new_score} did not beat {current}.")
```

### Search a file for a keyword

```python
keyword = "python"
with open("file3.txt", "r") as f:
    count = f.read().lower().count(keyword)
print(f'"{keyword}" appears {count} time(s).')
```

### Replace placeholders in a file

```python
with open("file2.txt", "r") as f:
    content = f.read()

filled = content.replace("######", "donkey")

with open("file2_filled.txt", "w") as f:
    f.write(filled)
```

---

## Getting Started

No external packages are needed — everything uses the Python standard library.

**Requirements:** Python 3.8+

```bash
# Clone the repo
git clone https://github.com/Amna-Iftikhar418/Python.git
cd python

# Verify Python version
python --version   # should print Python 3.8 or higher

# Run any snippet directly
python -c "
with open('file.txt') as f:
    print(f.read())
"
```

---

## Learning Path

If you are working through these exercises for the first time, suggested order:

1. `myfile.txt` — open and read your first file
2. `file.txt` — practice reading multiple lines
3. `hiscore.txt` — read a number, compare, write back
4. `file2.txt` — find-and-replace inside a file
5. `file3.txt` — search for keywords, count occurrences
6. `tables/` — generate files programmatically with a loop

---

## Author

**Amna Iftikhar** — Aspiring Agentic AI & Software Engineer
