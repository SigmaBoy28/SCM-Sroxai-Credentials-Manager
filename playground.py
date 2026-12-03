import sqlite3

db = sqlite3.connect("vault.db")

cursor = db.cursor()

# cursor.execute("""
# INSERT INTO credentials (Name, Password, Created_at)
# VALUES (?, ?, ?)
# """, ("Test01", "abcdefg", "1234"))

cursor.execute("SELECT name FROM credentials;")

names = [row[0] for row in cursor.fetchall()]

print(names)
db.commit()
