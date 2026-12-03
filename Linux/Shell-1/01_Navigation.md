# 01 — Linux Shell Navigation

## 1. What is the Linux Shell?

The **Linux Shell** is a command-line interface (CLI) that allows users to interact with the operating system using commands.

## 2. Important Navigation Commands

### 2.1 `pwd` — Print Working Directory

Shows your current directory.

```bash
pwd
```

### 2.2 `ls` — List Files and Directories

Displays files and folders in the current directory.

```bash
ls
```

Useful options:

```bash
ls -l       # Detailed list
ls -a       # Show hidden files
ls -la      # Detailed list including hidden files
```

### 2.3 `cd` — Change Directory

Moves between directories.

```bash
cd Documents
```

Other examples:

```bash
cd ..       # Move one directory back
cd ~        # Go to home directory
cd /        # Go to root directory
cd -        # Return to previous directory
```

## 3. Absolute vs Relative Paths

| Type | Meaning | Example |
|---|---|---|
| Absolute path | Full path from root | `/home/user/Documents` |
| Relative path | Path from current directory | `Documents/Projects` |

## 4. Practical Example

Run these commands one by one:

```bash
pwd
ls
ls -la
cd Documents
pwd
cd ..
pwd
cd ~
pwd
```

**Note:** The `Documents` folder may not exist on your system. If it doesn't, use a folder shown by `ls`.

## 5. Practice Questions

1. What is a Linux Shell?
2. What does `pwd` display?
3. What is the purpose of `ls`?
4. What is the difference between `ls -l` and `ls -a`?
5. What does `cd ..` do?
6. What is the difference between absolute and relative paths?

## 6. Hands-on Tasks

- [ ] Display your current directory.
- [ ] List files and folders.
- [ ] Display hidden files.
- [ ] Move into a folder.
- [ ] Move one directory backward.
- [ ] Navigate to your home directory.
- [ ] Display your current location again.

**Goal:** Navigate the Linux file system confidently using the shell.