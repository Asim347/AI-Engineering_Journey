# 04 — Bash Scripting

## 1. What is Bash Scripting?

Bash scripting allows us to write multiple shell commands in a file and execute them together.

A Bash script usually has the `.sh` extension.

**Example:** Instead of typing five commands individually, we can put them into one script and run it.

## 2. Create Your First Bash Script

Create a file:

```bash
touch hello.sh
```

Open it in VS Code and add:

```bash
#!/bin/bash

echo "Hello, Asim!"
echo "Welcome to Linux Shell II"
echo "Learning Bash Scripting"
```

## 3. Understanding the Script

| Code | Meaning |
|---|---|
| `#!/bin/bash` | Specifies the Bash interpreter |
| `echo` | Displays text |
| `.sh` | Common Bash script extension |

## 4. Make the Script Executable

```bash
chmod +x hello.sh
```

Run it:

```bash
./hello.sh
```

Alternatively, run it directly through Bash:

```bash
bash hello.sh
```

## 5. Variables in Bash

Variables store values.

```bash
#!/bin/bash

name="Asim"
course="AI Engineering"

echo "My name is $name"
echo "I am learning $course"
```

## 6. Taking User Input

Use `read` to accept input from the user.

```bash
#!/bin/bash

echo "Enter your name:"
read name

echo "Welcome, $name!"
```

## 7. Running a Python Program Using Bash

Suppose you have a Python file named `main.py`.

**main.py**

```python
print("Hello from Python!")
print("My program is running through Bash.")
```

Create another file named `run.sh`.

**run.sh**

```bash
#!/bin/bash

echo "Starting Python program..."

python main.py

echo "Program finished."
```

Run it:

```bash
chmod +x run.sh
./run.sh
```

If your system uses `python3`, replace `python` with `python3`.

## 8. Practical Example — System Information

Create `system_info.sh`:

```bash
#!/bin/bash

echo "===== System Information ====="

echo "Current User:"
whoami

echo "Current Directory:"
pwd

echo "Date and Time:"
date

echo "Files and Folders:"
ls -la

echo "===== Script Completed ====="
```

Run:

```bash
bash system_info.sh
```

## 9. Practice Questions

1. What is Bash scripting?
2. What is the purpose of `#!/bin/bash`?
3. Why do we use the `.sh` extension?
4. What does `chmod +x` do?
5. How do you execute a Bash script?
6. How do you declare a variable in Bash?
7. What is the purpose of `read`?

## 10. Hands-on Practice

- [ ] Create `hello.sh`.
- [ ] Display three messages using `echo`.
- [ ] Create a variable containing your name.
- [ ] Display the variable.
- [ ] Accept user input using `read`.
- [ ] Create `run.sh`.
- [ ] Execute a Python program through `run.sh`.
- [ ] Display a completion message.

**Goal:** Write and execute a Bash script that runs your Python program.