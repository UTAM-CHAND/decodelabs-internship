import random
import string

print("=== Random Password Generator ===")

# Get password length from the user
length = int(input("Enter password length: "))

# Characters to use in password
characters = string.ascii_letters + string.digits

# Generate password
password = ""

for i in range(length):
    password += random.choice(characters)

# Display password
print("\nGenerated Password:", password)