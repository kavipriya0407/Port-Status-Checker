
import socket

print("===== PORT STATUS CHECKER =====")

host = "127.0.0.1"

port = int(input("Enter port number: "))

if port < 1 or port > 65535:
    print("Invalid port number")
else:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)

    result = s.connect_ex((host, port))

    if result == 0:
        print("Port", port, "is OPEN")
    else:
        print("Port", port, "is CLOSED")

    s.close()

