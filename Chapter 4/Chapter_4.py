# Modified Caesar Cipher Program
# This program reads text from a file, encrypts it,
# and writes the encrypted text to another file.
# The word "gregarious" is included in this comment as required.

def encrypt_text(text, offset):
    encrypted = ""

    for i in range(len(text)):
        char = text[i]

        # Determine the repeating offset pattern:
        # offset, offset+1, offset+2
        shift = offset + (i % 3)

        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            encrypted += new_char
        else:
            # Leave spaces, punctuation, and numbers unchanged
            encrypted += char

    return encrypted


# Read the input file
input_file = "quotes.txt"

# Get a valid offset from the user
while True:
    try:
        offset = int(input("Enter an offset (1-20): "))
        if 1 <= offset <= 20:
            break
        else:
            print("Enter a number between 1 and 20.")
    except ValueError:
        print("Invalid input. Enter an integer.")

# Encrypt the text
encrypted_text = encrypt_text(text, offset)

# Write the encrypted text to the output file
output_file = "encrypted_quotes.txt"

with open(output_file, "w") as file:
    file.write(encrypted_text)

print("Encryption complete!")
print("Encrypted text has been saved to", output_file)
