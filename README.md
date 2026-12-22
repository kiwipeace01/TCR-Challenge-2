# Delivery trucks over sockets

A small simulation of a delivery company, with one server and three trucks that talk to it over TCP. The server gives the next address to whichever truck is free and keeps a log of the deliveries.

I wrote it in Python in April 2020, as the second challenge for Technocrats Robotics, my university's robotics team. It only uses the standard library.

## How it works

- The server has six addresses, each with a delivery time between 8 and 20 seconds.
- Each truck connects on its own port, 9997, 9998 or 9999.
- A truck says `free` when it wants work. The server sends it an address and a time, and the truck says `busy` until that time is up.
- Every message ends with a line break, so messages that arrive together can still be told apart.
- When all the addresses are delivered, the server says `done`, the trucks stop, and so does the server.
- The server uses `select` to listen to all three trucks at once, without threads.

## Run it

Needs Python 3.8 or newer. Start the server and the three trucks in separate terminals:

```bash
python TCR2.py
python truck.py 1
python truck.py 2
python truck.py 3
```

A full run takes about half a minute. The list of deliveries is saved as `output.txt`. To save it somewhere else, start the server with `--log` and a file name.

`Experiment.py` is an earlier version of the server, and it does not work with `truck.py`.
