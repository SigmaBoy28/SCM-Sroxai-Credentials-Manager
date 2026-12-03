from pass_creator import pass_key
from cryptography.fernet import Fernet

def encryption():
    Keyword = input('Enter Keyword: ')

    key = pass_key(Keyword)
    cipher = Fernet(key)

    Text = input("Secret-text: ").encode()

    encrypted_text = cipher.encrypt(Text)
    print("ENCRYPTED TEXT: ", encrypted_text.decode())

if __name__ == "__main__":
    encryption()