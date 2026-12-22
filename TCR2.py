import argparse, select, socket

parser = argparse.ArgumentParser(description='Gives the next address to whichever truck is free.')
parser.add_argument('--log', default='output.txt', help='where to save the list of deliveries')
args = parser.parse_args()

location=['Pochinki','School','Gatka','Georgopol','Rozhok','Mylta']
time=['10','11','20','8','15','9']

#Create 3 TCP/IP sockets,one for each truck,and binding them
trucks = {}      #socket -> number of the truck it belongs to
for number,port in ((1,9997),(2,9998),(3,9999)):
    trucks[socket.create_server(('127.0.0.1',port))] = number

print("socket making done!")

rlist = list(trucks)
unread = {}      #connection of a truck -> the end of what it sent, if that was not a whole message

file = open(args.log,'w')

#Stop when every address is delivered and every truck has left
while location or unread:

    readable, _, _ = select.select(rlist,[],[])

    for s in readable:

        if s not in unread:
            connection, client_address = s.accept()
            print("New connection from Truck %d:"%trucks[s],client_address)
            trucks[connection] = trucks[s]
            unread[connection] = ''
            rlist.append(connection)
            continue

        try:
            data = s.recv(1024).decode('utf-8')
        except ConnectionError:
            data = ''

        if data == '':
            print("Truck %d has left"%trucks[s])
            rlist.remove(s)
            del unread[s]
            s.close()
            continue

        #Each message ends with a line break. Several can arrive at once, and the last one can be cut off.
        *messages, unread[s] = (unread[s]+data).split('\n')

        for message in messages:
            if message == 'free' and location:
                loc = location.pop(0)
                t = time.pop(0)
                s.sendall(str.encode(loc+" "+t+"\n"))
                print("%s goes to Truck %d"%(loc,trucks[s]))
                file.write("%s Truck %d\n"%(loc,trucks[s]))
            elif message == 'free':
                s.sendall(str.encode("done\n"))

file.close()
print("All deliveries are done")
