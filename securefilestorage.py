import os
from cryptography.fernet import Fernet

# Directory where encrypted files will be stored
STORAGE_DIR = "secure_storage"
KEY_FILE = "secret.key"

os.makedirs(STORAGE_DIR, exist_ok=True)


# -----------------------
# Key Management
# -----------------------
def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)
    return key


def load_key():
    if not os.path.exists(KEY_FILE):
        return generate_key()
    with open(KEY_FILE, "rb") as f:
        return f.read()


key = load_key()
cipher = Fernet(key)


# -----------------------
# Store File (Encrypted)
# -----------------------
def store_file(filepath):
    with open(filepath, "rb") as f:
        data = f.read()

    encrypted_data = cipher.encrypt(data)

    filename = os.path.basename(filepath)
    stored_path = os.path.join(STORAGE_DIR, filename + ".enc")

    with open(stored_path, "wb") as f:
        f.write(encrypted_data)

    print(f"File encrypted and stored at: {stored_path}")


# -----------------------
# Retrieve File (Decrypt)
# -----------------------
def retrieve_file(filename, output_path):
    stored_path = os.path.join(STORAGE_DIR, filename + ".enc")

    if not os.path.exists(stored_path):
        print("File not found!")
        return

    with open(stored_path, "rb") as f:
        encrypted_data = f.read()

    decrypted_data = cipher.decrypt(encrypted_data)

    with open(output_path, "wb") as f:
        f.write(decrypted_data)

    print(f"File retrieved and decrypted to: {output_path}")


# -----------------------
# Example Usage
# -----------------------
if __name__ == "__main__":
    while True:
        print("\n1. Store File")
        print("2. Retrieve File")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            path = input("Enter file path: ")
            store_file(path)

        elif choice == "2":
            name = input("Enter original filename: ")
            output = input("Output file path: ")
            retrieve_file(name, output)

        elif choice == "3":
            break