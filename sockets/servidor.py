import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5000))

server.listen(5)

print("Servidor esperando conexiones...")

while True:

    client, addr = server.accept()

    print(f"Conexion desde {addr}")

    mensaje = client.recv(1024).decode()

    print("Cliente dice:", mensaje)

    client.send("Hola cliente".encode())

    client.close()
