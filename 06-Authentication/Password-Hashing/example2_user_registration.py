
from pwdlib import PasswordHash

# Create hashing object
password_hash = PasswordHash.recommended()

# Temporary user database
users = {}

# Registration
username = "asim"
password = "Python@2026"

# Hash the password
hashed_password = password_hash.hash(password)

# Store username and hash
users[username] = hashed_password

print("Registration successful!")
print("Stored user:", users)

# Login
login_username = "asim"
login_password = "Python@2026"

# Check username and password
if login_username in users:
    if password_hash.verify(login_password, users[login_username]):
        print("Login successful!")
    else:
        print("Incorrect password!")
else:
    print("User not found!")
