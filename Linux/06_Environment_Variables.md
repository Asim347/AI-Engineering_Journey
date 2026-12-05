# 02 — Linux Environment Variables

## 1. What are Environment Variables?

Environment variables are named values that store information used by the operating system and applications.

Examples:
- System paths
- Usernames
- Configuration settings
- Application settings

## 2. View Environment Variables

### 2.1 Display All Variables

```bash
printenv
```

### 2.2 Display a Specific Variable

```bash
echo $HOME
```

Other examples:

```bash
echo $PATH
echo $USER
echo $SHELL
```

## 3. Create an Environment Variable

Use `export` to create a variable:

```bash
export MY_NAME="Asim"
```

Display it:

```bash
echo $MY_NAME
```

Output:

```text
Asim
```

## 4. Difference Between Local and Environment Variables

### Local Shell Variable

```bash
PROJECT="AI Engineering"
```

This variable is available in the current shell.

### Environment Variable

```bash
export PROJECT="AI Engineering"
```

This variable is also available to programs started from that shell.

## 5. Remove an Environment Variable

Use `unset`:

```bash
unset MY_NAME
```

Check it:

```bash
echo $MY_NAME
```

## 6. PATH Environment Variable

`PATH` tells the shell which directories to search when you run a command.

Display it:

```bash
echo $PATH
```

Add a directory temporarily:

```bash
export PATH="$PATH:/my/custom/bin"
```

This change only applies to the current shell session.

## 7. Practical Example

Run these commands:

```bash
export STUDENT="Asim"
export COURSE="AI Engineering"
export LEVEL="Beginner"

echo $STUDENT
echo $COURSE
echo $LEVEL

printenv STUDENT
unset LEVEL
echo $LEVEL
```

## 8. Important Commands Summary

| Command | Purpose |
|---|---|
| `printenv` | Display environment variables |
| `echo $NAME` | Display a variable's value |
| `export NAME=value` | Create an environment variable |
| `unset NAME` | Remove a variable |
| `echo $PATH` | Display command search paths |

## 9. Practice Questions

1. What is an environment variable?
2. What does `printenv` do?
3. What is the purpose of `export`?
4. What is the difference between a local and environment variable?
5. What does `unset` do?
6. What is the purpose of `PATH`?

## 10. Hands-on Practice

- [ ] Create a variable named `MY_NAME`.
- [ ] Store your name in it.
- [ ] Display its value.
- [ ] Create a variable named `MY_PROJECT`.
- [ ] Store `AI Engineering Journey` in it.
- [ ] Display all environment variables.
- [ ] Remove `MY_NAME` using `unset`.
- [ ] Verify that it has been removed.

**Goal:** Understand how environment variables store and share configuration information.