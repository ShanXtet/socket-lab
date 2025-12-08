import socket
import sys

# Client side တွင် socket creation မှာ AF_INET နဲ့ SOCK_STREAM ကို default parameter တွေ အနေနဲ့ သုံးထားတာပါ။
try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    print("Socket successfully created")

except socket.error as err:
    print(f"Socket creation failed with error's {err}")

port = 80

try: 
    host_ip = socket.gethostbyname('www.creativecodermm.com')
except socket.gaierror:
    print("There was an error resolving the host")
    sys.exit()
# connecting to the server
s.connect((host_ip, port))
print("The socket has successfully connected to www.creativecodermm.com on port 80")