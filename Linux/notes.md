# Linux Shell — Complete Notes


# Part 1 — Linux Shell I

## 1. Introduction to Linux Shell

### What is Linux Shell?

A Linux Shell is a command-line interface (CLI) that allows users to interact with an operating system using commands.

Instead of clicking buttons, users type commands to manage files, directories, applications, and system operations.

### Common Shell Commands

| Command | Purpose |
|---|---|
| `pwd` | Display current directory |
| `ls` | List files and folders |
| `cd` | Change directory |
| `clear` | Clear terminal screen |
| `whoami` | Display current username |
| `date` | Display date and time |

**Note:** We use Git Bash on Windows to practice Linux-style commands.

## 2. Directory Navigation

### 2.1 pwd — Print Working Directory

Displays the current working directory.

```bash
pwd
```

### 2.2 ls — List Directory Contents

Displays files and folders.

```bash
ls
```

Useful options:

```bash
ls -l       # Detailed listing
ls -a       # Show hidden files
ls -la      # Detailed listing including hidden files
```

### 2.3 cd — Change Directory

Moves between directories.

```bash
cd Documents
cd ..       # Move one directory backward
cd ~        # Go to home directory
cd /        # Go to root directory
cd -        # Return to previous directory
```

### 2.4 Absolute and Relative Paths

| Type | Definition | Example |
|---|---|---|
| Absolute Path | Full path from the root directory | `/home/user/Documents` |
| Relative Path | Path based on current directory | `Documents/Projects` |

### Windows Drives in Git Bash

Git Bash represents Windows drives using Linux-style paths.

| Windows Path | Git Bash Path |
|---|---|
| `C:\` | `/c` |
| `D:\` | `/d` |
| `E:\` | `/e` |

Example:

```bash
cd /d
cd /d/Asim/AI-Engineery_Journey
pwd
```

## 3. File and Directory Operations

### 3.1 touch — Create Files

Creates an empty file.

```bash
touch notes.txt
```

### 3.2 mkdir — Create Directories

Creates a new directory.

```bash
mkdir projects
```

### 3.3 cp — Copy Files

Copies a file.

```bash
cp notes.txt backup.txt
```

Copy a file into a directory:

```bash
cp notes.txt projects/
```

Copy a complete directory:

```bash
cp -r projects projects_backup
```

### 3.4 mv — Move or Rename Files

Move a file:

```bash
mv notes.txt projects/
```

Rename a file:

```bash
mv old.txt new.txt
```

### 3.5 rm — Delete Files

Delete a file:

```bash
rm notes.txt
```

Delete a directory and its contents:

```bash
rm -r projects
```

**Warning:** `rm` can permanently delete files. Always verify the path before executing it.

### 3.6 cat — Display File Contents

```bash
cat notes.txt
```

Display multiple files:

```bash
cat file1.txt file2.txt
```

### 3.7 Adding Content to Files

Using `echo`:

```bash
echo "Hello Linux" > notes.txt
```

Append content:

```bash
echo "New line" >> notes.txt
```

| Symbol | Meaning |
|---|---|
| `>` | Write content and overwrite existing content |
| `>>` | Append content without overwriting |

Other useful commands:

```bash
head notes.txt       # First 10 lines
tail notes.txt       # Last 10 lines
wc -l notes.txt      # Count lines
```

## 4. Pipes and grep

### 4.1 What is a Pipe?

A pipe (`|`) sends the output of one command as input to another command.

Syntax:

```bash
command1 | command2
```

Example:

```bash
ls | grep ".txt"
```

This filters the directory listing to show matching filenames.

### 4.2 What is grep?

`grep` searches for specific words or patterns in files and command output.

Search for a word:

```bash
grep "ERROR" server.log
```

Search without case sensitivity:

```bash
grep -i "error" server.log
```

Display line numbers:

```bash
grep -n "ERROR" server.log
```

Count matching lines:

```bash
grep -c "ERROR" server.log
```

Search multiple log files:

```bash
grep "ERROR" *.log
```

### 4.3 Combining Pipes and grep

```bash
cat server.log | grep "ERROR"
```

This sends the contents of `server.log` to `grep`, which displays only lines containing `ERROR`.

A simpler alternative is:

```bash
grep "ERROR" server.log
```

### 4.4 Important Log Analysis Commands

```bash
grep "ERROR" server.log
grep "WARNING" server.log
grep -n "ERROR" server.log
grep -c "ERROR" server.log
cat server.log | grep "INFO"
wc -l server.log
```

### 4.5 Log File Example

```text
2026-12-03 08:00:01 INFO Server started successfully
2026-12-03 08:02:30 WARNING High memory usage detected
2026-12-03 08:03:12 ERROR Database connection failed
2026-12-03 08:04:45 INFO Database connection restored
2026-12-03 08:06:10 ERROR Authentication failed
2026-12-03 08:10:15 SUCCESS Backup completed
```

**Log analysis** helps developers identify errors, warnings, and important system events.

---

# Part 2 — Linux Shell II

## 5. File Permissions

### 5.1 What are File Permissions?

File permissions determine who can read, modify, or execute files and access directories.

Linux has three permission categories:

| Category | Symbol | Meaning |
|---|---|---|
| Owner | `u` | File owner |
| Group | `g` | Users belonging to the group |
| Others | `o` | Other system users |

### 5.2 Types of Permissions

| Permission | Symbol | Numeric Value | Meaning |
|---|---|---:|---|
| Read | `r` | 4 | Read file contents |
| Write | `w` | 2 | Modify file contents |
| Execute | `x` | 1 | Execute a file |

### 5.3 Understanding ls -l

Example:

```text
-rwxr-xr--
```

Explanation:

- `-` means regular file.
- `rwx` means owner has read, write, and execute permissions.
- `r-x` means group has read and execute permissions.
- `r--` means others have read-only permissions.

### 5.4 What is chmod?

`chmod` means Change Mode. It modifies file permissions.

Add execute permission:

```bash
chmod +x script.sh
```

Remove execute permission:

```bash
chmod -x script.sh
```

Give owner read and write permissions:

```bash
chmod u+rw notes.txt
```

Remove write permission:

```bash
chmod -w notes.txt
```

### 5.5 Numeric Permissions

Permission values:

- Read = 4
- Write = 2
- Execute = 1

Examples:

| Number | Permissions |
|---|---|
| 7 | Read + Write + Execute |
| 6 | Read + Write |
| 5 | Read + Execute |
| 4 | Read only |

Common permission settings:

```bash
chmod 755 script.sh
chmod 644 notes.txt
chmod 700 private.sh
```

| Permission | Owner | Group | Others |
|---|---|---|---|
| 755 | Read, Write, Execute | Read, Execute | Read, Execute |
| 644 | Read, Write | Read | Read |
| 700 | Read, Write, Execute | None | None |

**Important:** Git Bash on Windows may not display or enforce Linux permissions in exactly the same way as a native Linux filesystem. WSL or a Linux machine is preferable for full permission practice.

## 6. Environment Variables

### 6.1 What are Environment Variables?

Environment variables are named values that store information used by the operating system and applications.

Examples include:

- Username
- System paths
- Application configuration
- Project settings

### 6.2 Display Environment Variables

Display all variables:

```bash
printenv
```

Display a specific variable:

```bash
echo $HOME
echo $PATH
echo $USER
echo $SHELL
```

### 6.3 Create a Shell Variable

```bash
PROJECT="AI Engineering"
echo $PROJECT
```

This variable is available in the current shell.

### 6.4 Create an Environment Variable

Use `export`:

```bash
export PROJECT="AI Engineering"
echo $PROJECT
```

Exported variables are also available to programs started from that shell.

### 6.5 Remove an Environment Variable

Use `unset`:

```bash
unset PROJECT
echo $PROJECT
```

### 6.6 Understanding PATH

`PATH` is an environment variable containing directories where the shell searches for executable commands.

Display PATH:

```bash
echo $PATH
```

Temporarily add a directory:

```bash
export PATH="$PATH:/my/custom/bin"
```

This change applies to the current shell session.

### 6.7 Environment Variable Example

```bash
export STUDENT="Asim"
export COURSE="AI Engineering"
export LEVEL="Beginner"

echo $STUDENT
echo $COURSE
echo $LEVEL
```

**Note:** Variables created this way normally disappear when the terminal session closes unless configured in a shell startup file.

## 7. curl and SSH

### 7.1 What is curl?

`curl` is a command-line tool used to transfer data between a computer and a server.

Common uses:

- Access websites.
- Test APIs.
- Download files.
- Send HTTP requests.

### 7.2 Useful curl Commands

Access a website:

```bash
curl https://example.com
```

Display HTTP response headers:

```bash
curl -I https://example.com
```

Download a file:

```bash
curl -O https://example.com/index.html
```

Display only the HTTP status code:

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://example.com
```

Check curl version:

```bash
curl --version
```

### 7.3 HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | Success |
| 301 | Permanent redirect |
| 404 | Not found |
| 500 | Internal server error |

### 7.4 What is SSH?

SSH stands for **Secure Shell**.

It is a network protocol used to securely connect to and manage remote computers.

Common uses:

- Access remote Linux servers.
- Manage cloud servers.
- Execute commands remotely.
- Transfer files securely using related tools.

### 7.5 SSH Connection Syntax

```bash
ssh username@server-ip
```

Example:

```bash
ssh user@192.168.1.100
```

A connection requires a reachable server and valid authentication credentials.

Check SSH version:

```bash
ssh -V
```

### 7.6 Generate SSH Keys

Generate an Ed25519 key pair:

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

List SSH files:

```bash
ls ~/.ssh
```

| File | Purpose |
|---|---|
| `id_ed25519` | Private key |
| `id_ed25519.pub` | Public key |

**Security rule:** Never share your private SSH key. Only share your public key when required.

## 8. Bash Scripting

### 8.1 What is Bash Scripting?

Bash scripting allows users to write multiple shell commands in a file and execute them together.

Bash scripts commonly use the `.sh` extension.

### 8.2 Create Your First Bash Script

Create a file:

```bash
touch hello.sh
```

Add this content:

```bash
#!/bin/bash

echo "Hello, Asim!"
echo "Welcome to Linux Shell II"
echo "Learning Bash Scripting"
```

### 8.3 Understanding the Script

| Code | Meaning |
|---|---|
| `#!/bin/bash` | Specifies the Bash interpreter |
| `echo` | Displays text |
| `.sh` | Common Bash script extension |

### 8.4 Execute a Bash Script

Give execute permission:

```bash
chmod +x hello.sh
```

Execute it:

```bash
./hello.sh
```

Alternatively:

```bash
bash hello.sh
```

### 8.5 Variables in Bash

Variables store values.

```bash
#!/bin/bash

name="Asim"
course="AI Engineering"

echo "My name is $name"
echo "I am learning $course"
```

### 8.6 Taking User Input

Use `read` to receive input from the user.

```bash
#!/bin/bash

echo "Enter your name:"
read name

echo "Welcome, $name!"
```

### 8.7 Running a Python Program Using Bash

Create a Python file named `main.py`:

```python
print("Hello from Python!")
print("My program is running through Bash.")
```

Create a Bash file named `run.sh`:

```bash
#!/bin/bash

echo "Starting Python program..."

python main.py

echo "Program finished."
```

Run:

```bash
bash run.sh
```

If your Python installation uses `python3`, replace `python` with `python3`.

### 8.8 System Information Script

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

Execute:

```bash
bash system_info.sh
```

---

# Part 3 — Important Command Reference

## 9. Navigation

| Command | Purpose |
|---|---|
| `pwd` | Show current directory |
| `ls` | List files |
| `ls -la` | Show detailed files including hidden |
| `cd folder` | Enter a directory |
| `cd ..` | Move backward |
| `cd ~` | Go home |
| `cd /` | Go to root |
| `clear` | Clear terminal |

## 10. File Management

| Command | Purpose |
|---|---|
| `touch file.txt` | Create an empty file |
| `mkdir folder` | Create a directory |
| `cp file1 file2` | Copy a file |
| `cp -r dir1 dir2` | Copy a directory |
| `mv old new` | Move or rename |
| `rm file.txt` | Delete a file |
| `rm -r folder` | Delete a directory |
| `cat file.txt` | Display contents |
| `echo "text" > file` | Write or overwrite |
| `echo "text" >> file` | Append content |

## 11. Pipes and Search

| Command | Purpose |
|---|---|
| `grep "word" file` | Search for a word |
| `grep -i "word" file` | Ignore case |
| `grep -n "word" file` | Show line numbers |
| `grep -c "word" file` | Count matching lines |
| `command1 \| command2` | Pipe output |
| `wc -l file` | Count lines |
| `head file` | First 10 lines |
| `tail file` | Last 10 lines |

## 12. Permissions and Variables

| Command | Purpose |
|---|---|
| `ls -l` | View permissions |
| `chmod +x file` | Add execute permission |
| `chmod 755 file` | Set numeric permissions |
| `chmod 644 file` | Set numeric permissions |
| `printenv` | Display environment variables |
| `export NAME=value` | Create environment variable |
| `echo $NAME` | Display variable |
| `unset NAME` | Remove variable |
| `echo $PATH` | Display command search paths |

## 13. curl, SSH and Scripts

| Command | Purpose |
|---|---|
| `curl https://example.com` | Access website |
| `curl -I URL` | Display HTTP headers |
| `curl --version` | Check curl version |
| `ssh -V` | Check SSH version |
| `ssh user@server-ip` | Connect to remote server |
| `ssh-keygen -t ed25519` | Generate SSH keys |
| `bash script.sh` | Execute Bash script |
| `./script.sh` | Execute executable script |

---

# Part 4 — Important Concepts

## 14. Common Linux Symbols

| Symbol | Meaning |
|---|---|
| `.` | Current directory |
| `..` | Parent directory |
| `~` | Home directory |
| `/` | Root directory |
| `>` | Overwrite output |
| `>>` | Append output |
| `\|` | Pipe |
| `*` | Wildcard |
| `$` | Access variable value |
| `#` | Comment in a Bash script |

## 15. Useful Terminal Shortcuts

| Shortcut | Purpose |
|---|---|
| `Ctrl + L` | Clear terminal |
| `Ctrl + C` | Stop running command |
| `Tab` | Autocomplete |
| `Up Arrow` | Previous command |
| `Down Arrow` | Next command |
| `Shift + Insert` | Paste in Git Bash |

---

# Part 5 — Final Learning Checklist

## Linux Shell I

- [ ] Understand Linux Shell and CLI.
- [ ] Practice `pwd`, `ls`, and `cd`.
- [ ] Understand absolute and relative paths.
- [ ] Create files and directories.
- [ ] Practice `cp`, `mv`, `rm`, and `cat`.
- [ ] Add content using `echo`.
- [ ] Understand pipes.
- [ ] Search log files using `grep`.
- [ ] Complete 20 shell exercises on log files.

## Linux Shell II

- [ ] Understand read, write, and execute permissions.
- [ ] Practice `chmod`.
- [ ] Understand numeric permissions.
- [ ] Create and display environment variables.
- [ ] Understand the `PATH` variable.
- [ ] Access websites using `curl`.
- [ ] Understand HTTP status codes.
- [ ] Understand SSH and SSH keys.
- [ ] Create and execute Bash scripts.
- [ ] Run a Python program using a Bash script.

---

# Final Practical Project

## Create a Bash Script to Run a Python Program

**Project structure:**

```text
Linux-Practice/
├── main.py
└── run.sh
```

### main.py

```python
print("AI Engineering Journey")
print("Linux Shell II Practical Project")
print("Python program executed successfully!")
```

### run.sh

```bash
#!/bin/bash

echo "=============================="
echo "Starting Python Application"
echo "=============================="

python main.py

echo "=============================="
echo "Application Completed"
echo "=============================="
```

### Execute the Project

```bash
chmod +x run.sh
./run.sh
```

Alternatively:

```bash
bash run.sh
```

**Expected result:**

```text
==============================
Starting Python Application
==============================
AI Engineering Journey
Linux Shell II Practical Project
Python program executed successfully!
==============================
Application Completed
==============================
```

## Learning Outcome

After completing Linux Shell I and II, you should be able to:

1. Navigate directories using shell commands.
2. Manage files and directories.
3. Search and analyze log files.
4. Understand Linux file permissions.
5. Work with environment variables.
6. Access websites and test HTTP responses using curl.
7. Understand remote connections using SSH.
8. Automate tasks using Bash scripts.
9. Execute Python programs through shell scripts.

**End of Linux Shell I & II Notes.**