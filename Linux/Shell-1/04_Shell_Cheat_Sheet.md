# 04 — Linux Shell Cheat Sheet

## 1. Navigation Commands

| Command | Description |
|---|---|
| `pwd` | Show current directory |
| `ls` | List files and folders |
| `ls -l` | Detailed file listing |
| `ls -a` | Show hidden files |
| `cd folder` | Enter a directory |
| `cd ..` | Go one directory back |
| `cd ~` | Go to home directory |
| `cd /` | Go to root directory |
| `clear` | Clear terminal screen |

## 2. File and Directory Commands

| Command | Description |
|---|---|
| `touch file.txt` | Create an empty file |
| `mkdir folder` | Create a directory |
| `cp file1 file2` | Copy a file |
| `cp -r dir1 dir2` | Copy a directory |
| `mv file folder/` | Move a file |
| `mv old.txt new.txt` | Rename a file |
| `rm file.txt` | Delete a file |
| `rm -r folder` | Delete a directory |
| `cat file.txt` | Display file contents |

## 3. Adding and Reading Content

| Command | Description |
|---|---|
| `echo "Hello" > file.txt` | Write or overwrite content |
| `echo "Hello" >> file.txt` | Append content |
| `cat file.txt` | Read file contents |
| `cat > file.txt` | Enter multiple lines until Ctrl+D |
| `head file.txt` | Show first 10 lines |
| `tail file.txt` | Show last 10 lines |
| `wc -l file.txt` | Count lines |

## 4. Pipes and grep

| Command | Description |
|---|---|
| `grep "ERROR" file.log` | Search for ERROR |
| `grep -i "error" file.log` | Case-insensitive search |
| `grep -n "ERROR" file.log` | Show matching line numbers |
| `grep -c "ERROR" file.log` | Count matching lines |
| `cat file.log \| grep "ERROR"` | Filter file output |
| `ls \| grep ".txt"` | Find matching filenames |

## 5. Useful Symbols

| Symbol | Meaning |
|---|---|
| `>` | Redirect output and overwrite |
| `>>` | Append output |
| `\|` | Pipe output into another command |
| `*` | Match multiple characters |
| `.` | Current directory |
| `..` | Parent directory |
| `~` | Home directory |

## 6. Important Notes

- Linux commands are generally case-sensitive.
- Use `Tab` for command and filename autocomplete.
- Use the Up Arrow to access previous commands.
- Use `Ctrl + C` to interrupt a running command.
- Use `Ctrl + L` to clear the terminal.
- Be careful with `rm`; deleted files may not be recoverable.

## 7. Quick Practice

```bash
pwd
ls -la
mkdir test
cd test
touch notes.txt
echo "Learning Linux" > notes.txt
cat notes.txt
cp notes.txt backup.txt
mv backup.txt copy.txt
grep "Linux" notes.txt
wc -l notes.txt
cd ..
```

**Goal:** Keep this cheat sheet as a quick reference while practicing Linux shell commands.