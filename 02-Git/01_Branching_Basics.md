1. What is a Branch?

A branch in Git is a separate line of development that allows us to work on new features or changes without affecting the main project.

The default branch is usually called main.

Example

Suppose we have a website project:

main — contains the stable project.

feature-login — used to develop a login system.

feature-dashboard — used to develop a dashboard.

We can work on these branches independently.

2. Why Do We Use Branches?

Branches help us to:

Develop new features safely.

Fix bugs without affecting the main code.

Test changes before adding them to the main project.

Allow multiple developers to work together.

Keep the main branch stable.

3. Important Git Branch Commands

3.1 Check Current Branch

git branch

Displays all local branches. The * indicates the current branch.

3.2 Create a New Branch

git branch branch-name

Creates a new branch without switching to it.

Example:

git branch feature-login

3.3 Switch to Another Branch

git switch branch-name

Example:

git switch feature-login

3.4 Create and Switch to a Branch

git switch -c branch-name

Example:

git switch -c feature-dashboard

This creates the branch and switches to it immediately.

3.5 Rename a Branch

git branch -m new-name

Example:

git branch -m feature-login user-login

3.6 Delete a Branch

git branch -d branch-name

Example:

git branch -d feature-login

This safely deletes a branch that has already been merged.

3.7 List All Local Branches

git branch

3.8 List All Remote Branches

git branch -r

3.9 List All Local and Remote Branches

git branch -a