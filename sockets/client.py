import socket 

HOST="127.27.105.53"
PORT=9000
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)# socekt.socket=>tcp client socket create krta hai 
client.connect((HOST,PORT))#connect server keh sath connection establish krta hai 
message="Hello from client"
client.sendall(message.encode())#server ko messages behjta hai ,encode means text ko bytes mei convert krta hai and kyunke socket bytes transfer krta hai isliye 
response=client.recv(1024)#
print("Server response:",response.decode())#decode=>received bytes ko text main convert krta hai 
client.close()

