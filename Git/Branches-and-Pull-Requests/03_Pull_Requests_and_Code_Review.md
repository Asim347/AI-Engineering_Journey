# 03 — Pull Requests and Code Review

## 1. What is a Pull Request (PR)?

A **Pull Request** is a request to merge changes from one branch into another branch on GitHub.

**Example:**
- `main` — original project.
- `feature-login` — branch containing new login functionality.
- Pull Request — request to merge `feature-login` into `main`.

**Important:** A Pull Request is a GitHub feature, not a Git command.

## 2. Why Do We Use Pull Requests?

- Review code before merging.
- Find bugs and mistakes.
- Discuss changes with team members.
- Maintain code quality.
- Collaborate with other developers.

## 3. What is Code Review?

**Code Review** means checking another developer's code before merging it.

During code review, developers:
- Check code quality.
- Identify errors.
- Suggest improvements.
- Approve or request changes.

## 4. Important Commands

### 4.1 Push a Branch to GitHub

```bash
git push -u origin feature-login
```

`-u` connects your local branch with its remote branch.

### 4.2 Check Remote Repositories

```bash
git remote -v
```

### 4.3 Check Current Branch

```bash
git branch
```

## 5. How to Create a Pull Request on GitHub

1. Create a new branch.
2. Make changes to your project.
3. Commit your changes.
4. Push your branch to GitHub.
5. Open your GitHub repository.
6. Click **Pull requests**.
7. Click **New pull request**.
8. Select:
   - **Base:** `main`
   - **Compare:** your feature branch
9. Click **Create pull request**.
10. Review the changes and merge when ready.

## 6. Pull Request Workflow

```text
Create Branch
     |
Make Changes
     |
Commit Changes
     |
Push to GitHub
     |
Create Pull Request
     |
Code Review
     |
Approve and Merge
```

## 7. Practice Questions

1. What is a Pull Request?
2. Why do developers create Pull Requests?
3. What is Code Review?
4. What is the difference between Git and GitHub?
5. What does `git push -u origin branch-name` do?
6. What are Base and Compare branches?

## 8. Hands-on Practice

- [ ] Create a new feature branch.
- [ ] Add a small Markdown file.
- [ ] Commit your changes.
- [ ] Push the branch to GitHub.
- [ ] Create a Pull Request.
- [ ] Review the changes.
- [ ] Merge the Pull Request.

**Goal:** Create and merge your first Pull Request on GitHub.