import socket
import threading

public_ip = "192.168.1.177"
port = 5000
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((public_ip, port))
my_name = input("Enter your name: ")
client.send(my_name.encode("utf-8"))

def receive_messages():
    while True:
        message = client.recv(1024).decode("utf-8")
        if message:
            print(f"\n{message}")

threading.Thread(target=receive_messages, daemon=True).start()

target = input("Who do you want to message? ")

while True:
    msg = input(f"")
    if msg.startswith("/to "):
        target = msg[4:]
        print(f"--- Switched chat to {target} ---")
        continue
    full_packet = f"{target}:{msg}"
    client.send(full_packet.encode("utf-8"))