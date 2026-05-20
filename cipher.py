# Caesar Cipher Program

# Function to encrypt message
def encrypt_message(message, shift):
    encrypted_text = ""

    for character in message:

        # Preserve spaces
        if character == " ":
            encrypted_text += " "

        # Encrypt uppercase letters
        elif character.isupper():
            encrypted_text += chr((ord(character) - 65 + shift) % 26 + 65)

        # Encrypt lowercase letters
        elif character.islower():
            encrypted_text += chr((ord(character) - 97 + shift) % 26 + 97)

        else:
            encrypted_text += character

    return encrypted_text


# Function to decrypt message
def decrypt_message(message, shift):
    return encrypt_message(message, -shift)


# Display menu
print("1. Encrypt Message")
print("2. Decrypt Message")

# User selects option
user_choice = input("Enter choice (1 or 2): ")

# User enters message
user_message = input("Enter message: ")

# User enters shift value
shift_value = int(input("Enter shift value: "))

# Encrypt message
if user_choice == "1":
    encrypted_result = encrypt_message(user_message, shift_value)
    print("Encrypted message:", encrypted_result)

# Decrypt message
elif user_choice == "2":
    decrypted_result = decrypt_message(user_message, shift_value)
    print("Decrypted message:", decrypted_result)

# Invalid option
else:
    print("Invalid choice!")