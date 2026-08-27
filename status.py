import requests

base_url='https://api.mcsrvstat.us/3/'
server_address='play.orthocraft.net'

address=base_url+server_address

response=requests.get(address)

data=response.json()

online=data["online"]

top="╔"+('═' * 6)+" Orthocarft status checker "+('═' * 6)+"╗"
top_length=len(top)

empty_line=f"║{' ' * (top_length-2)}║"

print(f"{top}\n{empty_line}")

if(online==True):
    
    ip="ip: "+data["ip"]
    port="port: "+str(data["port"])
    version="version: "+data["version"]
    hostname="hostname: "+data["hostname"]

    print(f"║{hostname:^{top_length-2}}║")
    print(f"║{ip:^{top_length-2}}║")
    print(f"║{port:^{top_length-2}}║")
    print(f"║{version:^{top_length-2}}║")
    
    print(f"{empty_line}\n╠{'═' * (top_length-2)}╣\n{empty_line}")

    players_online=data["players"]["online"]

    if(players_online>0):
        print(f"║{"👥 players online: "+str(players_online):^{top_length-3}}║\n{empty_line}")
        players=data["players"]["list"]
        for player in players:
            print(f"║{"👤 "+player["name"]:^{top_length-3}}║")        
    else:
        print(f"{"no players online :(":^{top_length}}")

else:
    print(f"║{"Server is not online :(":^{top_length}}║")

print(f"{empty_line}\n╚{'═' * (top_length-2)}╝\n")
