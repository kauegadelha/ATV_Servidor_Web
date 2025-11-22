from socket import *
import sys 

serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(('', 6789))  
serverSocket.listen(1)  

while True:
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()  
    
    try:
        # recebe a mensagem do cliente (requisicao http)
        message = connectionSocket.recv(1024).decode()

        filename = message.split()[1]
        f = open(filename[1:]) 
        outputdata = f.read()  
        
        # envia a linha de status do cabeçalho http
        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n".encode())
        connectionSocket.send("\r\n".encode()) 
        
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())

        connectionSocket.close()  
    
    except IOError:
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n".encode())
        connectionSocket.send("\r\n".encode())

        connectionSocket.close()

serverSocket.close()
sys.exit()  
