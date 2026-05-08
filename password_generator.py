import random
import string

print("🔐 PASSWORD GENERATOR")

# Ask password length
length = int(input("Enter password length: "))

# Define characters
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
special_characters = string.punctuation

# Combine all characters
all_characters = uppercase + lowercase + numbers + special_characters

# Generate password
password = ""

for i in range(length):
    password += random.choice(all_characters)

# Display password
print("\n✅ Strong Password Generated:")
print(password)