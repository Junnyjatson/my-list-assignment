# My List Assignment (Python)

This repo contains a beginner-friendly, step-by-step solution to a simple Python list exercise.  
It includes both a Python script and a Jupyter Notebook so you can run it however you prefer.

## What the program does (spec exactly as assigned)

1. Create an empty list called `my_list`.
2. Append the following elements to `my_list`: 10, 20, 30, 40. *(use `.append` four times)*
3. Insert the value `15` at the **second** position (index `1`) in the list.
4. Extend `my_list` with another list: `[50, 60, 70]`.
5. Remove the **last** element from `my_list`.
6. Sort `my_list` in ascending order.
7. Find and print the index of the value `30` in `my_list`.

---

## How to run the script (quickest)

```bash
python my_list_assignment.py
```

**Expected output (your numbers may be printed with labels like below):**
```
Step 1 — start: []
Step 2 — after appends: [10, 20, 30, 40]
Step 3 — after insert 15 at index 1: [10, 15, 20, 30, 40]
Step 4 — after extend [50, 60, 70]: [10, 15, 20, 30, 40, 50, 60, 70]
Step 5 — after pop last (removed 70): [10, 15, 20, 30, 40, 50, 60]
Step 6 — after sort ascending: [10, 15, 20, 30, 40, 50, 60]
Step 7 — index of 30 is: 3
```

> Note: Python uses **zero-based indexing**, so `3` means the 4th position.

---

## Step-by-step explanation (beginner friendly)

Open `my_list_assignment.py` or the notebook `my_list_assignment.ipynb` to see each step with comments.

**Key list methods used:**
- `append(x)` → adds one item to the end
- `insert(i, x)` → inserts `x` at position `i`
- `extend(list)` → adds all items from another list
- `pop()` → removes and returns the last item
- `sort()` → sorts the list in place (ascending by default)
- `index(x)` → returns the index of the first occurrence of `x`

---

## How to create the GitHub repo and submit your link

> You’ll publish the folder **my-list-assignment** to your own GitHub account and then submit that link.

### Option A — Using only your browser + Git
1. Go to **github.com**, click **New repository**.
2. Name it: **my-list-assignment** (public is fine).
3. **Do not** add any files (no README/license) so your local files push cleanly.
4. On your computer, open a terminal in the project folder and run:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: list operations assignment"
   git branch -M main
   git remote add origin https://github.com/<your-username>/my-list-assignment.git
   git push -u origin main
   ```
5. Your submission link will be:
   `https://github.com/<your-username>/my-list-assignment`

### Option B — Using GitHub CLI (if installed)
```bash
git init
git add .
git commit -m "Initial commit: list operations assignment"
gh repo create my-list-assignment --public --source=. --remote=origin --push
```
Your repo will open and give you the link.

---

## What to screenshot for your submission (if required)
- A screenshot of your GitHub repository page showing `my_list_assignment.py` and `README.md`.
- A screenshot of the terminal output after running `python my_list_assignment.py`, **or** the executed cells in `my_list_assignment.ipynb`.
