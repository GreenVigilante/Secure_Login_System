import sqlite3
import hashlib
import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 9999))
server.listen()

def connection(client):
    while True:
        client.send("Username: ".encode())
        username = client.recv(1024).decode()
        client.send("Password: ".encode())
        password = client.recv(1024).decode()
        password = hashlib.sha256(password.encode()).hexdigest()
        connection = sqlite3.connect("userdata.db")
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM userdata WHERE username = ? AND password = ?", (username, password))
        if cursor.fetchall():
            client.send("Login succesfull!".encode())
            break
        else:
            client.send("Login failed!".encode())
while True:
    client, addr = server.accept()
    threading.Thread(target=connection, args=(client,)).start()