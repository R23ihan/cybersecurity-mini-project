from cryptography.fernet import Fernet

# Generate key
key = Fernet.generate_key()
cipher = Fernet(key)

message = input("Enter message: ").encode()

# Encrypt
encrypted = cipher.encrypt(message)
print("\nEncrypted:", encrypted)

# Decrypt
decrypted = cipher.decrypt(encrypted)
print("Decrypted:", decrypted.decode())
print("\nKey Used:", key.decode())