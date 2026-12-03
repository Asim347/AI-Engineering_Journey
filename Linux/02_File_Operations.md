# 02 — Linux Shell File Operations

## 1. Introduction

Linux provides commands to create, copy, move, delete, and display files and directories.

## 2. Important Commands

### 2.1 `touch` — Create a File

Creates an empty file.

```bash
touch notes.txt
```

### 2.2 `mkdir` — Create a Directory

```bash
mkdir projects
```

### 2.3 `cp` — Copy Files

Copies a file to another location.

```bash
cp notes.txt backup.txt
```

Copy a file into a directory:

```bash
cp notes.txt projects/
```

Copy a directory and its contents:

```bash
cp -r projects projects_backup
```

### 2.4 `mv` — Move or Rename Files

Move a file:

```bash
mv notes.txt projects/
```

Rename a file:

```bash
mv notes.txt new_notes.txt
```

### 2.5 `rm` — Remove Files

Delete a file:

```bash
rm notes.txt
```

Delete a directory and its contents:

```bash
rm -r projects_backup
```

**Warning:** `rm` permanently removes files. Check the path before running it.

### 2.6 `cat` — Display File Contents

```bash
cat notes.txt
```

Display multiple files:

```bash
cat file1.txt file2.txt
```

## 3. Practical Example

Run these commands one by one in Git Bash:

```bash
mkdir shell-practice
cd shell-practice

touch notes.txt
echo "Learning Linux commands" > notes.txt

cat notes.txt

cp notes.txt backup.txt
mv backup.txt copy.txt

ls -l

rm copy.txt

cd ..
```

## 4. Command Summary

| Command | Purpose |
|---|---|
| `touch` | Create an empty file |
| `mkdir` | Create a directory |
| `cp` | Copy files |
| `mv` | Move or rename files |
| `rm` | Delete files |
| `cat` | Display file contents |

## 5. Practice Questions

1. What does `touch` do?
2. What is the difference between `cp` and `mv`?
3. How do you rename a file?
4. What does `rm` do?
5. How do you copy a complete directory?
6. What is the purpose of `cat`?


**Goal:** Learn how to manage files and directories using Linux shell commands.