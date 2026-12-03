import subprocess
import sys
import sqlite3
import hashlib
import getpass
import json


def install_libraries():
    """Installs required third-party libraries automatically."""
    required = ["cryptography", "colorama"]
    print("Installing required libraries...")
    for package in required:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    print("Libraries installed successfully!\n")


def create_database():
    """Creates vault.db and the credentials table if they don't exist."""
    print("Setting up SQLite database...")
    with sqlite3.connect("vault.db") as db:
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS credentials (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                Name TEXT NOT NULL,
                Password TEXT NOT NULL,
                Created_at TEXT NOT NULL
            )
        """)
        db.commit()
    print("Database 'vault.db' and 'credentials' table are ready!\n")


def hash_password(password: str) -> str:
    """Converts a plaintext password into a SHA-256 hex digest."""
    return hashlib.sha256(password.encode()).hexdigest()


def generate_master_credentials(filename: str = "config.json"):
    """Prompts for username and master password, hashes it, and saves to a JSON file."""
    print("--- Master Account Setup ---")
    username = input("Enter your desired Username: ").strip()
    
    while True:
        password = getpass.getpass("Enter your Master Password (hidden): ")
        confirm = getpass.getpass("Confirm Master Password (hidden): ")
        
        if password == confirm and password != "":
            hashed_pw = hash_password(password)
            
            config_data = {
                "username": username,
                "master_password": hashed_pw
            }
            
            with open(filename, "w") as f:
                json.dump(config_data, f, indent=4)
                
            print(f"\nSetup Complete! Credentials saved to '{filename}'.")
            return config_data
        else:
            print("Passwords did not match or were empty. Please try again.\n")


if __name__ == "__main__":
    install_libraries()
    create_database()
    generate_master_credentials()
