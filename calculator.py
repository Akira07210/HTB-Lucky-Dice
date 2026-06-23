import socket

HOST = "154.57.164.67"
PORT = 32414
playing=False
repertoire={}
 
def winner(repertoire):
    print(repertoire)
    record = 0
    winner = 0
    for player in repertoire: 
        if repertoire[player]>=record:
            winner = player
            record = repertoire[player]
    print(record, winner)
    return winner
 
 
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(('1' + "\n").encode())

    while True:
        rep = s.recv(4096)
        rep = rep.decode()
        if len(rep.strip())>0:
            print("new receive : ",rep)
        if "-----------   Round" in rep :
            playing=True
            continue
        if playing and "Player " in rep:
            tab_reponse = rep.split(":")
            nbrs = tab_reponse[1].strip().split()
            nbrs = list(map(int, nbrs))
            repertoire[tab_reponse[0].split()[1]] = sum(nbrs)
        
        elif playing : 
            playing=False 
            s.sendall((f"{winner(repertoire)}\n").encode())
            repertoire = {}
            
            
            
        
