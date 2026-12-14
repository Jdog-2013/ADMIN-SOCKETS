import struct
import threading
import time
import socket

host = "127.0.0.1"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((host, 5000))

counts = {}
window = {}
ban_list = []
lasttime = {}
msg = "rly twin"

while True:
    data, addr = sock.recvfrom(1024)
    now = time.time()
    ip = addr[0]

    if ip in ban_list:
        if now - lasttime[ip] >= 15:
            print("THIS DUDE IS ALREADY BANNED WHO DOES HE THINK HE IS")
            lasttime[ip] = now
            sock.sendto(msg.encode("utf-8"), addr)
        continue

    if ip not in window or now - window[ip] > 3:
        window[ip] = now
        counts[ip] = 0

    counts[ip] += 1

    if counts[ip] >= 15 and now - window[ip] <=3:
        ban_list.append(ip)
        lasttime[ip] = now
        print(f"Banned {ip}")
        sock.sendto(msg.encode("utf-8"), addr)
        continue

    gyaat = struct.unpack("!HI", data[:6]) 
    code = gyaat[0]
    number = gyaat[1]
    boobies = data[6:].decode("utf-8", errors="ignore")
    boobies = boobies[1:]
    print(f"secret code: {code}\n"
          f"Packet number: {number}\n"
          f"Message: {boobies}")
    print()