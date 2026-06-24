import socket

HEADER = 64
FORMAT = "utf-8"
PORT = 5050
SERVER = "127.0.0.1"  # the server's real IP when testing across devices
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)


def send(msg):
    message = msg.encode(FORMAT)
    length = str(len(message)).encode(FORMAT)
    length += b" " * (HEADER - len(length))  # pad to exactly HEADER bytes
    client.sendall(length)
    client.sendall(message)


send("Hello world")
send("DISCONNECT")
