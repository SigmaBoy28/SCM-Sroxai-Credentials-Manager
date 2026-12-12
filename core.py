#--------------------------IMPORTS--------------------------

import sqlite3
import time
import hashlib
import getpass
import base64
import json
import os

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from datetime import datetime
from colorama import Fore, Style, init
from cryptography.fernet import Fernet



#-------------------------INITIALISING------------------------

db = sqlite3.connect("vault.db")
cursor = db.cursor()

init(autoreset=True)

import json

with open("config.json", "r") as f:
    config = json.load(f)

User = config["username"]
Master_password = config["master_password"]

#-------------------------FUNCTIONS----------------------------


SCM = Fore.CYAN + Style.BRIGHT + "SCM: "

def Welcome():
    print(Fore.YELLOW +  "ACTIVATING: ", Fore.BLUE +  Style.BRIGHT + "SCM - SROXAI CREDENTIALS MANAGER")
    time.sleep(2)

    print(Fore.CYAN + Style.BRIGHT + r'''
  ╱$$$$$$   ╱$$$$$$  ╱$$      ╱$$
 ╱$$__  $$ ╱$$__  $$│ $$$    ╱$$$
│ $$  ╲__╱│ $$  ╲__╱│ $$$$  ╱$$$$
│  $$$$$$ │ $$      │ $$ $$╱$$ $$
 ╲____  $$│ $$      │ $$  $$$│ $$
 ╱$$  ╲ $$│ $$    $$│ $$╲  $ │ $$
│  $$$$$$╱│  $$$$$$╱│ $$ ╲╱  │ $$
 ╲______╱  ╲______╱ │__╱     │__╱
                     
''')
    time.sleep(2)

    print(Fore.BLUE + Style.BRIGHT + "SCM - SROXAI CREDENTIALS MANAGER ", Fore.GREEN + Style.BRIGHT + "ACTIVATED")
    time.sleep(1)

def login():
    username = input("Username: ")
    password = getpass.getpass("Master Password: ")

    if (
        username == User
        and hashlib.sha256(password.encode()).hexdigest() == Master_password
    ):
        print(Fore.GREEN + Style.BRIGHT + "LOGIN SUCCESSFUL")
        return True
    else:
        print(Fore.RED + Style.BRIGHT + "ACCESS DENIED")
        return False

def pass_key_creator(password: str) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=b"SROXAI_ARISE_FIFTY_ONE",
        iterations=480000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))


def encryption(key, text):
    cipher = Fernet(key)
    encrypted_text = cipher.encrypt(text)
    return encrypted_text.decode()

def decryption(key, text):
    cipher = Fernet(key)
    try: 
        decrypted_text = cipher.decrypt(text).decode()
        return decrypted_text
    except Exception:
        return None

def save_credentials():
    while True:
        print(SCM, "Opening save menu....")
        time.sleep(0.8)
        Name = input(Fore.BLUE + "NAME: " + Fore.RESET + Style.BRIGHT)
        if Name.lower() == "exit":
            print(SCM, "Exiting....")
            time.sleep(1)
            break
        time.sleep(0.5)
        
        key = input(Fore.GREEN + "KEY: " + Fore.RESET + Style.BRIGHT)
        if key.lower() == "exit":
                print(SCM, "Exiting...")
                time.sleep(1)
                break
        time.sleep(0.5)

        PassKey = pass_key_creator(key)
        Password = input(Fore.RED + "PASSWORD: " + Fore.RESET + Style.BRIGHT).encode()
        if Password.decode().lower() == "exit":
                print(SCM, "Exiting...")
                time.sleep(1)
                break
        
        encrypted_password = encryption(PassKey, Password)
        
        print(SCM, Fore.YELLOW + "Do you wish to save like this?")
        print(Fore.BLUE + "NAME: ", Name)
        print(Fore.GREEN + "KEY: ", key)
        print(Fore.RED + "PASSWORD: ", Password.decode())
        
        i = input("YOU: ")
        i = i.lower().strip().split()

        if "y" in i or "yes" in i:
            print(SCM, "Saving.....")
            created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute("""
INSERT INTO credentials (Name, Password, Created_at)
VALUES (?, ?, ?)
""", (Name, encrypted_password, created_at))
            db.commit()

            time.sleep(0.8)
            print(SCM, Fore.GREEN + "SAVE Succesful")
            time.sleep(1)

            break
        elif "exit" in i:
            exit()
        else:
            continue


        return Name, key, PassKey, Password

def load_credentials():
    while True:
        print(SCM, "Opening load menu....")
        time.sleep(0.8)
        print(SCM, "Retrieving list...")
        time.sleep(0.8)

        # Fetch both columns in one query and map ID (as string) -> Name
        cursor.execute("SELECT id, name FROM credentials ORDER BY name COLLATE NOCASE ASC")
        records = {str(row[0]): row[1] for row in cursor.fetchall()}

        # Display paired IDs and Names cleanly
        print(SCM)
        print(f"{'ID':<5} | NAME")
        print("-" * 20)
        for cred_id, cred_name in records.items():
            print(f"{cred_id:<5} | {cred_name}")


        choice = input(Fore.BLUE + "NAME or ID: " + Fore.RESET + Style.BRIGHT).strip()

        if choice.lower() == "exit":
            print(SCM, "Exiting...")
            time.sleep(1)
            break

        # Determine if user entered a valid ID or Name
        if choice in records:
            selected_name = records[choice]
        elif choice in records.values():
            selected_name = choice
        else:
            print(SCM, Fore.RED + Style.BRIGHT + "INVALID NAME OR ID")
            time.sleep(2)
            continue

        key = input(Fore.GREEN + "KEY: " + Fore.RESET + Style.BRIGHT)
        if key.lower() == "exit":
            print(SCM, "Exiting...")
            time.sleep(1)
            break

        pass_key = pass_key_creator(key)
        cursor.execute("SELECT password FROM credentials WHERE name = ?", (selected_name,))
        result = cursor.fetchone()

        if result:
            password = decryption(pass_key, result[0])
            print(SCM, "Processing....")
            time.sleep(1)

            if password:
                print(Fore.RED + "PASSWORD: " + Style.RESET_ALL, password)
                time.sleep(1)
                break
            else:
                print(SCM, Fore.RED + Style.BRIGHT + "Invalid KEY")
                time.sleep(2)



if __name__ == "__main__":
    Welcome()
    encryption("", "")
    decryption("", "")
    save_credentials()
    load_credentials()