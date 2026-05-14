import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("162.243.164.123", 5000))

client.send("Hola servidor".encode())

respuesta = client.recv(1024).decode()

print("Servidor responde:", respuesta)

client.close()
