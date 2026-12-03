import socket

#Initialize a TCP socket
servet = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 8080))
server.listen(5)


print("Server active and waiting...")


#Accept connerction
conn, addr = server.accept()
print(f"Connection from {addr}")
conn.sendall(b"welcome to the server!")
conn.close()
