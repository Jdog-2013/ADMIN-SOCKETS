import socket
import threading
host = "0.0.0.0"
port = 5000
clients = {}

def handle_client(conn):
    name = conn.recv(1024).decode("utf-8").strip()
    clients[name] = conn
    try:
        while True:
            raw_data = conn.recv(1024).decode("utf-8")
            if not raw_data:
                break
            target_name, message = raw_data.split(":", 1)
            if target_name in clients:
                clients[target_name].send(f"{name}: {message}".encode("utf-8"))
    except ConnectionResetError:
        pass
    finally:
        if name in clients:
            del clients[name]


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=handle_client, args=(conn,))
    thread.start()