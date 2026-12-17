import ctypes
import sys
import time

leaderboard = "socketstuff.py"
banserv = "SERVER.py"
chatclient = "CLIENT.py"
packetthread = "PACKETBOMBARD.py"
portscanner = "Portscanner.py"
creepcatcher = "LESSDEMANDING.py"
chatserv = "CHATSERV.py"

def runscript(jimmy):
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, f'"{jimmy}"', None, 1)

while True:
    time.sleep(1)
    print("Please choose from the followwing:")
    time.sleep(1)
    print("leaderboard, banserv, chatclient, chatserv, packetthread, portscanner or creepcatcher.")
    time.sleep(0.5)
    script = input("Please enter the script you would like to run: ").lower()

    if script == "leaderboard":
        runscript(leaderboard)
        print(f"Running {script}")

    elif script == "banserv":
        runscript(banserv)
        print(f"Running {script}")

    elif script == "chatclient":
        runscript(chatclient)
        print(f"Running {script}")

    elif script == "chatserv":
        runscript(chatserv)
        print(f"Running {script}")

    elif script == "packetthread":
        runscript(packetthread)
        print(f"Running {script}")

    elif script == "portscanner":
        runscript(portscanner)
        print(f"Running {script}")

    elif script == "creepcatcher":
        runscript(creepcatcher)
        print(f"Running {script}")

    else:
        print("That is not a script available.")
        continue