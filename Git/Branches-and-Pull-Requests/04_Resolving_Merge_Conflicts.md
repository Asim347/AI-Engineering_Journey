# 04 — Resolving Merge Conflicts

## 1. What is a Merge Conflict?

A **Merge Conflict** happens when Git cannot automatically combine changes from different branches.

**Example:** Two developers edit the same line in the same file differently.

## 2. Why Do Conflicts Happen?

- Two branches modify the same line.
- One branch deletes a file while another edits it.
- Git cannot determine which change should be kept.

## 3. How to Identify a Conflict

Run:

```bash
git status
```

Git will show files that need conflict resolution.

## 4. Understanding Conflict Markers

Git may display something like this inside a file:

```text
<<<<<<< HEAD
This is the main branch version.
=======
This is the feature branch version.
>>>>>>> feature-branch
```

Meaning:

- `<<<<<<< HEAD` — your current branch's version.
- `=======` — separates the two versions.
- `>>>>>>> feature-branch` — incoming branch's version.

## 5. How to Resolve a Conflict

1. Open the conflicted file in VS Code.
2. Review both versions.
3. Choose the correct code or combine both changes.
4. Remove the conflict markers.
5. Save the file.

Then run:

```bash
git add filename
git commit -m "Resolve merge conflict"
```

## 6. Useful Commands

Check conflicted files:

```bash
git status
```

After resolving:

```bash
git add .
git commit -m "Resolve merge conflict"
```

Cancel a merge if you want to return to the state before it started:

```bash
git merge --abort
```

## 7. Practice Questions

1. What is a merge conflict?
2. Why do merge conflicts happen?
3. What does `<<<<<<< HEAD` mean?
4. How do you resolve a conflict in VS Code?
5. What does `git merge --abort` do?

## 8. Hands-on Practice

- [ ] Create two branches.
- [ ] Edit the same line in a file on both branches.
- [ ] Commit the changes separately.
- [ ] Merge one branch into the other.
- [ ] Observe the conflict.
- [ ] Resolve it in VS Code.
- [ ] Commit the resolution.

**Goal:** Understand how to identify and resolve merge conflicts.