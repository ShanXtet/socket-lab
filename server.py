import socket
import sys
# Server side တွင် socket creation တည်ဆောက်
s = socket.socket(); 
# why not have AF_INET and SOCK_STREAM here like client.py?
# Because these are the default parameters for socket.socket()
# Defalut parameters are AF_INET and SOCK_STREAM
print("Socket successfully created")
def myname():
    print("myname")
port = 12345
# socket မှာ ip address နဲ့ port number ကို bind လုပ်
# '' ဆိုတာက localhost ကို ဆိုလိုတာပါ
s.bind(('localhost', port)) 
print ("socket binded to %s" %(port)) 

# server က  listen mode ဖြင့် client ရဲ့ request တွေကိုလက်ခံဖို့ ပြင်ဆင်ထား
s.listen(5) # 5 is count of unaccepted connections the system will allow before refusing new connections
print("Socket is listening")

# while loop က server ကို အမြဲတမ်း run ထားဖို့အတွက်ပါ
# ချိတ်ဆက်သမျှ client တွေကို လက်ခံဖို့အတွက်ပါ
while True:
    # client က ချိတ်ဆက်လာရင် request ကို accept လုပ်
    # c သည် client socket object ဖြစ်ပြီး address သည် client ရဲ့ address ဖြစ်
    c, addr = s.accept()
    print('Got connection from', addr)
    data = c.recv(1024).decode()
    print("Client says:", data)
    # client အား ချိတ်ဆက်မှုအတွက် message ပို့ပြီး encoding လုပ်
    c.send("Thank you for connecting".encode())
    c.close()
    break
