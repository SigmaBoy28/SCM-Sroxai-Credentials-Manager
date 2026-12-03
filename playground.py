import hashlib

password = "Suhas$2823$Sroxai"
p = hashlib.sha256(password.encode()).hexdigest()
print(p)