#A truck: python truck.py 1 (or 2, or 3)
import argparse
import socket
import sys
import time

parser = argparse.ArgumentParser(description='A truck that asks the server for addresses.')
parser.add_argument('number', type=int, choices=[1, 2, 3], help='which truck this is')
args = parser.parse_args()

ClientSocket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host = '127.0.0.1'
port = 9996 + args.number    #9997, 9998 or 9999

print('Waiting for connection')
try:
    ClientSocket.connect((host, port))
    print('Connection established')
except socket.error as e:
    sys.exit("There was an Error: " + str(e))

answers = ClientSocket.makefile()    #reads one line at a time

while True:

    ClientSocket.sendall(str.encode('free\n'))

    data = answers.readline().strip()
    if data == 'done' or data == '':    #nothing left to deliver, or the server has stopped
        break

    loc,t = data.split(" ")
    print(t)
    print(loc)

    timeout = time.time() + int(t)

    while time.time() < timeout:
        ClientSocket.sendall(str.encode('busy\n'))
        time.sleep(0.1)

    print("Delivery done,next")

ClientSocket.close()
print('No more deliveries')
