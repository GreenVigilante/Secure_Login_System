import socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost",9999))
while True:
    message = client.recv(1024).decode()
    client.send(input(message).encode())
    message = client.recv(1024).decode()
    client.send(input(message).encode())
    final = client.recv(1024).decode()
    print(final)
    if final == "Login succesfull!":
        break
    else:
        pass