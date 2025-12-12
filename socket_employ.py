import socket

target_ip = "localhost"
port = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.settimeout(5)
result = client.connect_ex((target_ip, port))


if result == 0:
    print(f"[+] Port {port} is open on {target_ip}")
else:
    print(f"[-] Port {port} is closed")
client.close()