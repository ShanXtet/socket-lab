import socket
# client တွင်လည်း socket တည်ဆောက်ပေးရန်လို
s = socket.socket()
port = 12345
s.connect(('127.0.0.1', port))
s.send("Hello server!".encode())
# recv(1024) သည် server ကနေ 1024 bytes အထိ data ကို ရယူဖို့အတွက်ပါ။ ထိုနောက် decode() ဖြင့် string အဖြစ် ပြောင်းလဲ
response = s.recv(1024).decode()
print("Server says:", response)
s.close()