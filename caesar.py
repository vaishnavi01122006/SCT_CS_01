def caesar_encrypt(text, shift):  
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a') 
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


# -------- Main Program --------
print("=== Caesar Cipher Program ===")
message = input("Enter the message: ")
shift = int(input("Enter the shift value: "))

print("\nChoose an option:")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1/2): ")

if choice == "1":
    encrypted_text = caesar_encrypt(message, shift)
    print("\nEncrypted Message:", encrypted_text)
elif choice == "2":
    decrypted_text = caesar_decrypt(message, shift)
    print("\nDecrypted Message:", decrypted_text)
else:
    print("\nInvalid choice!")
