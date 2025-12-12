import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(2)
sock.sendto(b"Hello DNS", ("8.8.8.8", 53))
try:
    data, _ = sock.recvfrom(1024)
    print(f"Response: {data}")
except socket.timeout:
    print("No response (possibly filtered)")


import socket  # Used for low-level network communication (TCP/UDP)

def send_message():
    # Target host running the service
    host = "192.168.100.50"
    port = 9091

    # Message the service expects to receive to reveal the flag
    message = "give me the flag"

    conn = socket.create_connection((host, port), timeout=5)
    conn.sendall(message.encode())           
    response = conn.recv(1024)              
    print(response.decode().strip())        
    conn.close()
    
# Entry point of the script
if __name__ == "__main__":
    send_message()