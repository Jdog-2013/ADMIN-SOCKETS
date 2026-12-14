import socket
import winsound
import time
import struct
import threading

host = socket.gethostbyname(socket.gethostname())

def triggeralert(attacker_ip):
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
            for i in range(10):
                  print("\n")
                  winsound.Beep(1200, 450)
                  winsound.Beep(800, 450)

sniffler = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)
sniffler.bind((host, 0))
sniffler.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
sniffler.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)
scanports = {}
lastalert = {}

while True:
      rawdata, addr = sniffler.recvfrom(65535)
      ipheader = struct.unpack("!BBHHHBBH4s4s", rawdata[:20])
      proto = ipheader[6]
      samuel = struct.unpack("!HH", rawdata[20 : 24])
      srcport = samuel[0]
      dstport = samuel[1]
      srcip = socket.inet_ntoa(ipheader[8])
      dstip = socket.inet_ntoa(ipheader[9])

      if proto == 6 and dstip == host and len(rawdata) >= 34 and rawdata[33] == 2:

            if srcip not in scanports:
                  scanports[srcip] =set()
            scanports[srcip].add(dstport)

            if len(scanports[srcip]) >=10 and time.time() - lastalert.get(srcip, 0) > 15:
                  lastalert[srcip] = time.time()
                  scanports[srcip].clear()
                  threading.Thread(target=triggeralert, args=(srcip,)).start()