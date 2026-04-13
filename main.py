import sys
import socket
from datetime import datetime

# Define a target
if len(sys.argv) == 2:
    # Translate hostname to IPv4
    target = socket.gethostbyname(sys.argv[1])
else:
    print("Please add a target hostname or IP address")

# Show scan info
print("=" * 45)
print("Scan Target: " + target)
print("Scanning started: " + str(datetime.now()))
print("=" * 45)

# Run the scan
try:
    # Scan the well-known ports of 1-1023
    for port in range(1,1023):
        print("Scanning port:", port)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)

        # Scan results
        result = s.connect_ex((target,port))
        if result == 0 :
            print("Port number {} is open".format(port))
        s.close()

# Interrupt a scan
except KeyboardInterrupt:
        print("\n Scan halted by user")
        sys.exit()
