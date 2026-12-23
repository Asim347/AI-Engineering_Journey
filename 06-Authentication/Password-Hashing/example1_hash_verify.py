
from pwdlib import PasswordHash

# Create password hashing object
password_hash = PasswordHash.recommended()

# Original password
password = "Python@2026"

# Generate password hash
hashed_password = password_hash.hash(password)

print("Original:", password)
print("Hashed:", hashed_password)

# Verify password
result = password_hash.verify(password, hashed_password)

print("Password correct:", result)
