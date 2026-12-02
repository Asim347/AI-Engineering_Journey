# 02 — Branching and Merging in Git

## 1. What is Branching?

Branching allows developers to work on different features independently without affecting the main project.

**Example:**

- `main` — stable project.
- `feature-login` — login development.
- `feature-dashboard` — dashboard development.

## 2. What is Merging?

**Merging** combines changes from one branch into another branch.

Example: After completing a login feature, we merge `feature-login` into `main`.

## 3. Important Commands

### 3.1 Switch to Main

```bash
git switch main
```

### 3.2 Merge a Branch

```bash
git merge branch-name
```

Example:

```bash
git merge feature-login
```

This merges `feature-login` into your current branch (`main`).

### 3.3 Check Branch Status

```bash
git branch
git status
```

### 3.4 Push Changes to GitHub

```bash
git push origin main
```

### 3.5 Delete a Merged Branch

```bash
git branch -d feature-login
```

## 4. Practical Example

Suppose you created a branch named `feature-login`.

**Step 1: Switch to the feature branch**

```bash
git switch feature-login
```

**Step 2: Make changes and commit**

```bash
git add .
git commit -m "Add login feature"
```

**Step 3: Switch to main**

```bash
git switch main
```

**Step 4: Merge the feature branch**

```bash
git merge feature-login
```

Now the changes from `feature-login` are included in `main`.

## 5. Types of Merging

| Type            | Meaning                                                           |
| --------------- | ----------------------------------------------------------------- |
| Fast-forward    | Main moves forward because there are no separate changes on main  |
| Three-way merge | Git combines changes using a common ancestor and both branch tips |

## 6. Practice Questions

1. What is merging in Git?
2. Why do we merge branches?
3. What does `git merge` do?
4. What is fast-forward merging?
5. What is a three-way merge?
6. Why should we switch to the target branch before merging?

## 7. Hands-on Practice

- [x] Create a branch named `feature-practice`.
- [x] Create a file named `feature.txt`.
- [x] Add some text to it.
- [x] Commit the changes.
- [x] Switch back to `main`.
- [x] Merge `feature-practice` into `main`.
- [x] Verify that `feature.txt` exists on `main`.

**Goal:** Learn how to merge feature branches into the main branch.
