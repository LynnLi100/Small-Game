import socket

HOST = '100.64.1.200'  # Replace with the host machine’s IP address
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(b"Hello world")
    print("Message sent.")
