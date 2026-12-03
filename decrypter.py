from pass_creator import pass_key
from cryptography.fernet import Fernet

def decryption():
    keyword = input("Enter Keyword: ")

    key = pass_key(keyword)
    cipher = Fernet(key)

    text = input("Enter encrypted text: ")
    try: 
        decrypted_text = cipher.decrypt(text).decode()
        print("DECRYPTED TEXT: ", decrypted_text)
    except Exception as e:
        print("SCS: Was the key correct?")

if __name__ == "__main__":
    decryption()