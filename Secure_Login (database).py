import sqlite3
import hashlib

connection = sqlite3.connect("userdata.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS userdata(
    id INTEGER PRIMANY KEY,
    username VARCHAR(255) NOT NULL,
    password VARCHAR(255) NOT NULL
)
""")

username1, password1 = "Jelly", hashlib.sha256("Jellypass".encode()).hexdigest()
username2, password2 = "joshy", hashlib.sha256("crainerisclass".encode()).hexdigest()
username3, password3 = "macdingl", hashlib.sha256("vivaladirt".encode()).hexdigest()
username4, password4 = "fartisass", hashlib.sha256("Ikindalikefart".encode()).hexdigest()
username5, password5 = "signora", hashlib.sha256("plssayyouloveme".encode()).hexdigest()

cursor.execute("INSERT INTO userdata (username, password) VALUES (?, ?)", (username1, password1))
cursor.execute("INSERT INTO userdata (username, password) VALUES (?, ?)", (username2, password2))
cursor.execute("INSERT INTO userdata (username, password) VALUES (?, ?)", (username3, password3))
cursor.execute("INSERT INTO userdata (username, password) VALUES (?, ?)", (username4, password4))
cursor.execute("INSERT INTO userdata (username, password) VALUES (?, ?)", (username5, password5))
connection.commit()