# 03 — Linux Shell Pipes and grep

## 1. What is a Pipe (`|`)?

A **pipe** sends the output of one command as input to another command.

**Syntax:**

```bash
command1 | command2
```

Example:

```bash
ls | grep ".txt"
```

This displays only filenames containing `.txt`.

## 2. What is grep?

`grep` searches for specific words or patterns inside files or command output.

### 2.1 Search for a Word

```bash
grep "error" log.txt
```

Displays lines containing `error`.

### 2.2 Case-Insensitive Search

```bash
grep -i "error" log.txt
```

Finds `error`, `ERROR`, and `Error`.

### 2.3 Display Line Numbers

```bash
grep -n "error" log.txt
```

### 2.4 Count Matching Lines

```bash
grep -c "error" log.txt
```

### 2.5 Search in Multiple Files

```bash
grep "error" *.log
```

## 3. Understanding Pipes with grep

Example:

```bash
cat server.log | grep "ERROR"
```

**Explanation:**

1. `cat server.log` displays the file contents.
2. `|` sends that output to the next command.
3. `grep "ERROR"` filters lines containing `ERROR`.

You can also use:

```bash
grep "ERROR" server.log
```

This is simpler when searching directly inside a file.

## 4. Practical Example — Log File Analysis

Create a sample log file:

```bash
cat > server.log <<EOF
INFO Server started
ERROR Database connection failed
INFO User logged in
WARNING Low memory
ERROR Login failed
INFO Server stopped
EOF
```

Search for errors:

```bash
grep "ERROR" server.log
```

Search without case sensitivity:

```bash
grep -i "error" server.log
```

Show matching line numbers:

```bash
grep -n "ERROR" server.log
```

Count errors:

```bash
grep -c "ERROR" server.log
```

Count all lines:

```bash
cat server.log | wc -l
```

Show only warning lines:

```bash
cat server.log | grep "WARNING"
```

## 5. Important Commands Summary

| Command | Purpose |
|---|---|
| `grep "word" file` | Search for a word |
| `grep -i` | Ignore uppercase/lowercase |
| `grep -n` | Show line numbers |
| `grep -c` | Count matching lines |
| `command1 \| command2` | Send output to another command |
| `wc -l` | Count lines |

## 6. Practice Questions

1. What is a pipe in Linux?
2. What is the purpose of `grep`?
3. What does `grep -i` do?
4. What does `grep -n` display?
5. What is the difference between `grep` and `cat`?
6. What does `wc -l` count?

## 7. Hands-on Tasks

- [ ] Create a file named `application.log`.
- [ ] Add at least 10 log entries.
- [ ] Search for the word `ERROR`.
- [ ] Search for `WARNING`.
- [ ] Display matching line numbers.
- [ ] Count the number of errors.
- [ ] Use a pipe to filter log output.
- [ ] Count the total number of lines.

**Goal:** Learn to filter and analyze log files using pipes and grep.