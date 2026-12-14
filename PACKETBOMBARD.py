import socket
import threading
import time
import struct
import random

host = "127.0.0.1"
port = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
print(repr(host), repr(port))
sock.connect((host, port))
msg = "btest"
epsteinfiles = []

def bombard():
    jimothy = random.randint(1, 60000)
    jonah = random.randint(1, 60000)
    poopyhead = struct.pack("!HI", jimothy, jonah)
    samuele = msg.encode("utf-8")
    maximus = poopyhead + samuele
    sock.sendall(maximus)

for i in range(30):
    bobby = threading.Thread(target=bombard)
    bobby.start()
    epsteinfiles.append(bobby)

mandem, addr = sock.recvfrom(1024)
print(f"uuuuh the server banned us twin", mandem.decode("utf-8"))