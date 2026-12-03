import socket 

HOST="0.0.0.0"
PORT=9000
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)#yeh socket.socket()=>tcp socket create krta hai ,AF_INET=>yeh IPv4 addressing use krta hai and SOCK_STREAM=>tcp connection ko use krta hai 
server.bind((HOST,PORT))#server ko ip and port keh sath connect krta hai ya attach krta hai 
server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)#iska purpose hai keh jo recently cloes TCP port ko dobara use krne ki permission de de takkeh baar baar address already in use ka error na aye 
server.listen()#yeh jo hai incoming connections hote hain unka wait krta hai 
print("Server is waiting for connection...")
while True:
    conn,addr=server.accept()#accept client ki connection request ko accept krta hai 
    client_ip=addr[0]
    client_port=addr[1]
    server_ip=conn.getsockname()[0]#getsockname =>accepted connection per server ka local IP deta hai 
    print("Client connected:",client_ip,client_port)
    if client_ip=="127.0.0.1" or client_ip==server_ip:
        message="LOCAL"
    else:
        message="REMOTE"
    data=conn.recv(1024)#client se max inti bytes le ga ==1024
    print("Client message:",data.decode())
    conn.sendall(message.encode())#ab client ko resposne send kr raha hai 
    conn.close()

