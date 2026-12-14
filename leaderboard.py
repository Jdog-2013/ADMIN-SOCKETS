import socket
import threading
import struct
import time
import winsound
import os

host = socket.gethostbyname(socket.gethostname())
sniffler = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)
sniffler.bind((host, 0))
sniffler.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
sniffler.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)

dns_cache = {}
scan_ports = {}
last_alert = {}
Leaderboard = {}
iplock = threading.Lock()

def leaderboard():
      os.system("")
      while True:
            time.sleep(0.25)

            with iplock:
                  top = sorted(Leaderboard.items(), key=lambda x: x[1], reverse=True)[:10]

            output = ["\033[H\033[J"]
            output.append("=== LIVE NETWORK LEADERBOARD (Top 10) ===")
            output.append(f"{'HOST / IP':<40} | {'PACKETS':<10}")
            output.append("-" * 55)
            for hostname, count in top:
                  output.append(f"{hostname:<40} | {count:<10}")

            print("\n".join(output), flush=True)

def trigger_alert(attacker_ip):
            RED_BG = "\033[41m\033[1;97m"
            RESET = "\033[0m"

            print("\n" * 2)
            print(f"{RED_BG}============================================================{RESET}")
            print(f"{RED_BG}  [!!!] CRITICAL INTRUSION ALERT: PORT SCAN DETECTED [!!!]  {RESET}")
            print(f"{RED_BG}============================================================{RESET}")
            print(f"{RED_BG}  ATTACKER IP : {attacker_ip:<43}{RESET}")
            print(f"{RED_BG}  TIME        : {time.strftime('%H:%M:%S'):<43}{RESET}")
            print(f"{RED_BG}  STATUS      : ACTIVE RECONNAISSANCE ON LOCAL HOST        {RESET}")
            print(f"{RED_BG}============================================================{RESET}")
            print("\n") 

            for i in range(20):
                  winsound.Beep(1200, 150)
                  winsound.Beep(800, 150)

threading.Thread(target=leaderboard, daemon=True).start()
while True:
        parts = []
        raw_data, addr = sniffler.recvfrom(65535)
        ip_header = struct.unpack("!BBHHHBBH4s4s", raw_data[:20])
        proto = ip_header[6]
        if proto ==6 or proto == 17:
            bobby = struct.unpack("!HH", raw_data[20:24])
            src_port = bobby[0]
            dst_port = bobby[1]
            if proto == 17 and (src_port == 53 or dst_port == 53) and len(raw_data) > 40:
                  pos = 40
                  while pos < len(raw_data):
                        length = raw_data[pos]
                        if length == 0 or length > 192:
                              break

                        pos += 1
                        parts.append(raw_data[pos : pos + length].decode("utf-8", errors="ignore"))
                        pos += length
                  domain = ".".join(parts)
                  print(domain)
    
            src_ip = socket.inet_ntoa(ip_header[8])
            dst_ip = socket.inet_ntoa(ip_header[9])
            remote_ip = dst_ip if src_ip == host else src_ip

            if proto == 6 and dst_ip == host and len(raw_data) >= 34 and raw_data[33] == 2:
                  print(f"SOMEONES KNOCKING AT THE DOOR {src_ip} peeped at {dst_port}")

                  if src_ip not in scan_ports:
                        scan_ports[src_ip] = set()

                  scan_ports[src_ip].add(dst_port)

                  if len(scan_ports[src_ip]) >=10 and time.time() - last_alert.get(src_ip, 0) > 15:
                    threading.Thread(target=trigger_alert, args=(src_ip,)).start()
                    last_alert[src_ip] = time.time()
                    scan_ports[src_ip].clear()
                  
            if remote_ip not in dns_cache:
                  try:
                        info = socket.gethostbyaddr(remote_ip)
                        dns_cache[remote_ip] =info[0]

                  except Exception:
                        dns_cache[remote_ip] = remote_ip

            targetname = dns_cache[remote_ip]
            with iplock:
                  Leaderboard[targetname] = Leaderboard.get(targetname, 0) + 1