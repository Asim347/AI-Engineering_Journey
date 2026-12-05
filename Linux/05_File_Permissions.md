# 01 — Linux File Permissions

## 1. What are File Permissions?

File permissions control who can read, write, or execute files and directories.

Linux has three permission categories:

| Category | Meaning |
|---|---|
| `u` | Owner (user) |
| `g` | Group |
| `o` | Others |

## 2. Types of Permissions

| Permission | Symbol | Meaning |
|---|---|---|
| Read | `r` | Read a file |
| Write | `w` | Modify a file |
| Execute | `x` | Execute a file or enter a directory |

## 3. Understanding ls -l

Run:

```bash
ls -l
```

Example output:

```text
-rwxr-xr--
```

Meaning:

- `-` = regular file
- `rwx` = owner can read, write, execute
- `r-x` = group can read and execute
- `r--` = others can only read

## 4. What is chmod?

`chmod` means **Change Mode**. It changes file permissions.

### 4.1 Add Execute Permission

```bash
chmod +x script.sh
```

### 4.2 Remove Write Permission

```bash
chmod -w notes.txt
```

### 4.3 Give Owner Read and Write Permissions

```bash
chmod u+rw notes.txt
```

### 4.4 Remove Execute Permission

```bash
chmod -x script.sh
```

## 5. Numeric Permissions

Each permission has a number:

| Permission | Value |
|---|---:|
| Read (r) | 4 |
| Write (w) | 2 |
| Execute (x) | 1 |

Examples:

| Number | Permissions |
|---|---|
| 7 | Read + Write + Execute |
| 6 | Read + Write |
| 5 | Read + Execute |
| 4 | Read only |

### Common chmod Examples

```bash
chmod 755 script.sh
chmod 644 notes.txt
chmod 700 private.sh
```

- `755`: Owner gets all permissions; group and others get read and execute.
- `644`: Owner gets read and write; group and others get read only.
- `700`: Only the owner gets permissions.

## 6. Hands-on Practice

Create a test file:

```bash
touch test.sh
```

Check its permissions:

```bash
ls -l test.sh
```

Add execute permission:

```bash
chmod +x test.sh
```

Check again:

```bash
ls -l test.sh
```

Try numeric permissions:

```bash
chmod 755 test.sh
ls -l test.sh
```

## 7. Practice Questions

1. What are file permissions?
2. What does `r`, `w`, and `x` mean?
3. What is the purpose of `chmod`?
4. What does `chmod +x` do?
5. What does permission `755` mean?
6. What is the difference between `644` and `700`?

**Goal:** Understand and modify file permissions using chmod.