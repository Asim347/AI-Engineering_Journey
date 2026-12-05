# 03 — curl and SSH Basics

## 1. What is curl?

`curl` is a command-line tool used to transfer data between your computer and a server.

Common uses:
- Access websites.
- Test APIs.
- Download files.
- Send HTTP requests.

## 2. Basic curl Commands

### 2.1 Check a Website

```bash
curl https://example.com
```

Displays the website's response.

### 2.2 Display HTTP Headers

```bash
curl -I https://example.com
```

Shows response headers, such as HTTP status and content type.

### 2.3 Download a File

```bash
curl -O https://example.com/index.html
```

Saves the file using its original filename.

### 2.4 Display Only the HTTP Status Code

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://example.com
```

Common HTTP status codes:

| Code | Meaning |
|---|---|
| 200 | Success |
| 301 | Permanent redirect |
| 404 | Not found |
| 500 | Internal server error |

## 3. What is SSH?

**SSH (Secure Shell)** is a network protocol that allows you to securely connect to and manage another computer remotely.

Common uses:
- Connect to remote Linux servers.
- Manage cloud servers.
- Access remote machines.
- Execute commands remotely.

## 4. Basic SSH Syntax

```bash
ssh username@server-ip
```

Example:

```bash
ssh user@192.168.1.100
```

This attempts to connect to the computer at that IP address using the username `user`.

You need a reachable server and valid login credentials.

## 5. Generate an SSH Key

SSH keys allow secure authentication without entering your account password each time.

Generate a key:

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

Check your SSH files:

```bash
ls ~/.ssh
```

Common files:

| File | Purpose |
|---|---|
| `id_ed25519` | Private key |
| `id_ed25519.pub` | Public key |

**Important:** Never share your private key. Only share your public key when required.

## 6. Check SSH Version

```bash
ssh -V
```

Check curl version:

```bash
curl --version
```

## 7. Practical Examples

Try these commands in Git Bash:

```bash
curl -I https://example.com
curl https://example.com
ssh -V
curl --version
```

You can practice SSH key generation without connecting to a remote server:

```bash
ssh-keygen -t ed25519 -C "practice@example.com"
```

Accept the default file location when prompted. You can set a passphrase or leave it empty.

## 8. Practice Questions

1. What is curl?
2. What is the purpose of `curl -I`?
3. What is an HTTP status code?
4. What does HTTP 404 mean?
5. What is SSH?
6. What is the difference between a public key and a private key?
7. Why should you never share your private SSH key?

## 9. Hands-on Practice

- [ ] Check the curl version.
- [ ] Check the SSH version.
- [ ] Access `https://example.com` using curl.
- [ ] Display website response headers.
- [ ] Display the HTTP status code.
- [ ] Generate an SSH key pair.
- [ ] List the files inside `~/.ssh`.

**Goal:** Understand how to access websites, test HTTP responses, and securely connect to remote computers.