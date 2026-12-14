import socket
import threading

target = "192.168.1.205"
Threads = []
open_ports = []

def scan_that_port_babyy(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    if s.connect_ex((target, port)) == 0:
        try:
            banner = s.recv(1024)
        except socket.timeout:
            banner = "dumbah thing dont wanna speak"

        except Exception:
            banner = "banner did not pass english"

        open_ports.append((port, banner))

    s.close()


for port in range(0, 65535):
    t = threading.Thread(target=scan_that_port_babyy, args=(port, ))
    Threads.append(t)
    t.start()

for t in Threads:
    t.join()

for port, banner in sorted(open_ports):
    print(f"Port {port} is open!|Banner: {banner}")

print("scan complete!")