# 🧮 The Broken Calculator: a team Git activity

Someone shipped a calculator where **not a single button works**. Your team of 3–4 will fix it using a real team Git workflow:

**fork → clone → branch → commit → push → pull request → review → merge → pull**

```
master   ●───────────────────────────────────────────●   (release: everything works)
          \                                         /
dev        ●────●────●────●────●────●────●────●────●      (team integration branch)
                 \  /  \  /  \  /  \  /
feature/*         ●     ●     ●     ●                    (one branch per function)
```

| Branch | What it's for | Who commits to it directly? |
|---|---|---|
| `master` | Finished, working code only | **Nobody.** It only changes through one final pull request from `dev`. |
| `dev` | Where the team's work comes together | **Nobody.** It only changes through pull requests from feature branches. |
| `feature/<name>` | One function, one person | You |

> 🚫 **Golden rule:** never commit directly to `master` or `dev`. Every change goes through a pull request.

---

## The 13 broken buttons

All 13 are in **`operations.py`**. Each one has instructions and examples written above it.

**Buttons 1–8 are on the calculator menu already.** You just fix the function.

| # | Function | What it should do |
|---|---|---|
| 1 | `add(a, b)` | a + b |
| 2 | `subtract(a, b)` | a − b |
| 3 | `multiply(a, b)` | a × b |
| 4 | `divide(a, b)` | a ÷ b (raise `ValueError` if b is 0) |
| 5 | `square(x)` | x² |
| 6 | `power(base, exponent)` | base to the power of exponent |
| 7 | `factorial(n)` | n! (raise `ValueError` if n is negative) |
| 8 | `random_number(low, high)` | random whole number from low to high, both included |

**Buttons 9–13 are NOT on the menu yet.** You fix the function **and** add its menu item to `calculator.py`, both in the same pull request. See [Adding a menu item](#adding-a-menu-item-buttons-913).

| # | Function | What it should do | Menu item needed? |
|---|---|---|---|
| 9 | `modulo(a, b)` | remainder of a ÷ b (raise `ValueError` if b is 0) | ✏️ Yes, option `9` |
| 10 | `negate(x)` | flip the sign: 5 → −5 (the +/− button) | ✏️ Yes, option `10` |
| 11 | `percentage(part, whole)` | what % part is of whole (raise `ValueError` if whole is 0) | ✏️ Yes, option `11` |
| 12 | `absolute(x)` | distance from zero, **without** using `abs()` | ✏️ Yes, option `12` |
| 13 | `cube(x)` | x³ | ✏️ Yes, option `13` |

---

## Who does what

Decide roles **before you touch a keyboard.**

**Team of 4**

| Person | Role | Functions |
|---|---|---|
| A | **Team Lead** (owns the fork) | `add`, `factorial`, `modulo` ✏️ |
| B | Developer | `subtract`, `power`, `negate` ✏️ |
| C | Developer | `multiply`, `random_number`, `percentage` ✏️ |
| D | Developer | `divide`, `square`, `absolute` ✏️, `cube` ✏️ |

**Team of 3**

| Person | Role | Functions |
|---|---|---|
| A | **Team Lead** (owns the fork) | `add`, `factorial`, `modulo` ✏️, `divide` |
| B | Developer | `subtract`, `power`, `negate` ✏️, `square` |
| C | Developer | `multiply`, `random_number`, `percentage` ✏️, `absolute` ✏️, `cube` ✏️ |

✏️ = you must also add a menu item in `calculator.py`.

Write your names in here before you start:

- Team Lead (A): ______________
- B: ______________
- C: ______________
- D: ______________

---

## Part 1: Team Lead sets up the fork (Lead only, ~5 min)

Everyone else watches the Lead's screen during this part.

1. Open the class repository link from your teacher and click **Fork** (top right).
2. ⚠️ **Untick "Copy the `master` branch only".** You need the `dev` branch too!
   *(Missed it? You'll fix it in step 6.)*
3. Click **Create fork**. Your team now has its own copy: `github.com/<lead-username>/<repo-name>`.
4. Add your teammates: **Settings → Collaborators → Add people**, then type each teammate's GitHub username.
   Teammates must **accept the invite** from their email or from github.com/notifications.
5. Turn on the automatic checks: open the **Actions** tab and click **"I understand my workflows, go ahead and enable them"**.
6. Check the branch dropdown (top left of the Code tab). If you **can't see `dev`**, create it: type `dev` into the branch dropdown and click **Create branch dev from master**.
7. *(Recommended)* Protect the important branches: **Settings → Branches → Add branch ruleset** (or *Add rule*). Target `master` and `dev` and tick **Require a pull request before merging**.

---

## Part 2: Everyone clones the team fork (~5 min)

Everyone does this, **including the Lead**. Use the **team fork's** URL, not the teacher's.

```bash
git clone https://github.com/<lead-username>/<repo-name>.git
cd <repo-name>
git switch dev
```

Now run the calculator and the scoreboard to see how broken things are:

```bash
python calculator.py
```

```bash
python check.py
```

(On Mac you may need `python3` instead of `python`.)

You should see `Score: 0 / 13`. Your job is to get it to 13 / 13, with every button on the menu.

---

## Part 3: The feature-branch loop (repeat for each function)

Do this **once for each function you own.** One function = one branch = one pull request.

### Step 1: Get the latest `dev` (PULL)

Your teammates may have merged work since you last looked. **Always start here.**

```bash
git switch dev
git pull origin dev
```

### Step 2: Create your feature branch from `dev` (BRANCH)

Name it `feature/<function-name>`:

```bash
git switch -c feature/add
```

Check you're on it with `git branch`. The `*` shows your current branch.

### Step 3: Fix your function

Open `operations.py`. Find **your** function and delete the `raise NotImplementedError(...)` line. Then write the code.

Test it:

```bash
python check.py
```

Your function should show ✅ WORKING.

**Buttons 9–13 only:** now add the menu item. Follow [Adding a menu item](#adding-a-menu-item-buttons-913) below.

Then try your button for real in `python calculator.py`.

> Only change **your own function** (and your own menu line). Don't touch `test_operations.py` or `check.py`. If a test fails, fix your code, not the test.

### Step 4: Commit (COMMIT)

```bash
git status
git add operations.py
git commit -m "Fix add() function"
```

If you also changed `calculator.py` (buttons 9–13), add that file too:

```bash
git add operations.py calculator.py
git commit -m "Fix modulo() and add it to the menu"
```

Write a short message that says *what* you did.

### Step 5: Push your branch to GitHub (PUSH)

```bash
git push -u origin feature/add
```

### Step 6: Open a pull request into `dev` (PULL REQUEST)

1. On the team fork on GitHub, click the yellow **Compare & pull request** banner.
2. ⚠️ **Check the dropdowns at the top:**
   - **base repository** = *your team's fork* (**not** the teacher's repo!)
   - **base** = `dev`
   - **compare** = `feature/add`
3. Fill in the checklist in the description and click **Create pull request**.
4. Wait for the automatic check to finish. You want a green ✅.

### Step 7: A teammate reviews and merges (REVIEW → MERGE)

**Someone other than the author** does this:

1. Open the PR and go to **Files changed**. Read the code.
2. Leave at least one comment. A question or a compliment is fine.
3. Click **Review changes → Approve**.
4. Click **Merge pull request**, then **Delete branch**.

### Step 8: Everyone pulls the new `dev` (PULL)

```bash
git switch dev
git pull origin dev
python check.py
```

Your score should go up each time someone's PR is merged. 🎉

**Back to Step 1 for your next function.**

---

### Adding a menu item (buttons 9–13)

The menu lives in the `MENU` list near the top of `calculator.py`. Each line is one button:

```python
("4", "Divide          a / b", operations.divide, 2, float),
#  ↑        ↑                          ↑           ↑    ↑
# number  label on screen          function     inputs type (float or int)
```

Add **one new line at the end of the list** for your function. Use the menu number from the table above. Work out for yourself how many inputs it needs and which type!

Run `python calculator.py` and check that your button shows up and gives the right answer.

> ⚠️ **Expect merge conflicts here.** Up to 5 people are adding a line to the end of the same list. If your PR says *"This branch has conflicts"*, follow the steps in [Part 5, step 5](#part-5-merge-conflict-challenge-10-min) and **keep both lines**. Then make sure the menu numbers are still in order.

---

## Part 4: Release, `dev` → `master` (whole team, ~5 min)

When `python check.py` on `dev` shows **13 / 13** *and* buttons 9–13 all appear in `python calculator.py`:

1. On GitHub, open a new pull request with **base: `master`** ← **compare: `dev`** (still inside your team's fork).
2. The automatic check now runs in **strict mode**: every single function must pass.
3. The **Team Lead** merges it after **every** team member has approved.

`master` now holds a working calculator. 🚀

---

## Part 5: Merge-conflict challenge (~10 min)

Real teams edit the same files at the same time. Let's cause a conflict on purpose.

1. **Everyone at the same time:** pull `dev`, then create a branch called `feature/team-<yourname>`.
2. Open `TEAM.md` and add **your own row** at the bottom of the table.
3. Commit, push and open a PR into `dev`.
4. Merge the **first** PR. The others will now say **"This branch has conflicts that must be resolved"**.
5. Fix each conflict on your own computer:

   ```bash
   git switch dev
   git pull origin dev
   git switch feature/team-<yourname>
   git merge dev
   ```

   Open `TEAM.md`. You'll see something like:

   ```
   <<<<<<< HEAD
   | Sam | sam-codes | subtract, power |
   =======
   | Alex | alex-dev | add, factorial |
   >>>>>>> dev
   ```

   **Keep both rows** and delete the `<<<<<<<`, `=======` and `>>>>>>>` lines. Then:

   ```bash
   git add TEAM.md
   git commit -m "Resolve merge conflict in TEAM.md"
   git push
   ```

6. The PR becomes mergeable again. Review it, merge it, repeat for the next one.
7. When everyone is in `TEAM.md`, do one more **`dev` → `master`** release PR.

---

## Part 6: Hand it in

From your team fork on GitHub, open **one** pull request **to the teacher's repository**:

- **base repository:** the teacher's repo, **base:** `master`
- **head repository:** your team fork, **compare:** `master`
- **Title:** `Team <name>: calculator fixed`

Your teacher will look at your **pull requests, reviews and commit history**, not just the final code.

---

## ✅ Success checklist

- [ ] Every team member has at least **3 merged pull requests**
- [ ] Buttons 9–13 all appear on the calculator menu and work
- [ ] Every PR went `feature/*` → `dev`
- [ ] Every PR was **reviewed and approved by someone other than its author**
- [ ] No commits were made directly to `dev` or `master`
- [ ] `python check.py --strict` passes on `master`
- [ ] At least one merge conflict was resolved
- [ ] Release PR `dev` → `master` merged
- [ ] Hand-in PR opened to the teacher's repo

---

## 🆘 Help!

| Problem | Fix |
|---|---|
| `python` not found | Try `python3`, or `py` on Windows |
| I committed on `dev` by mistake | Don't push! Run `git switch -c feature/<name>` to move the commit onto a new branch. Then `git switch dev` and `git reset --hard origin/dev`. Ask your teacher if unsure. |
| I can't push: *permission denied* | Has the Lead added you as a collaborator, and did you accept the invite? |
| My PR went to the teacher's repo! | Close it. Open a new one and set **base repository** to your team's fork. |
| `dev` branch is missing from the fork | The Lead creates it: branch dropdown → type `dev` → *Create branch dev from master* |
| Actions check doesn't run | The Lead must enable workflows in the **Actions** tab (Part 1, step 5) |
| `git pull` says *"Your local changes would be overwritten"* | Commit or stash your work first: `git stash`, then `git pull`, then `git stash pop` |
| Which branch am I on? | `git branch` or `git status` |
| My new button doesn't show in the calculator | You fixed the function but haven't added its line to `MENU` in `calculator.py` |
| `AttributeError: module 'operations' has no attribute ...` | Typo in the function name in your menu line |

### Command cheat sheet

```text
git switch dev                 go to the dev branch
git pull origin dev            get the team's latest work
git switch -c feature/xyz      create a new branch and move to it
git status                     what's changed? which branch am I on?
git add <file>                 stage a file for commit
git commit -m "message"        save a snapshot
git push -u origin feature/xyz send your branch to GitHub (first time)
git push                       send more commits (after the first time)
git log --oneline --graph --all   see the history as a picture
```
