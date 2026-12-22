# Delivery trucks over sockets

A small simulation of a delivery company, with one server and three trucks that talk to it over TCP. The server gives the next address to whichever truck is free and keeps a log of the deliveries.

I wrote it in Python in April 2020, as the second challenge for Technocrats Robotics, my university's robotics team. It only uses the standard library.

## How it works

- The server has six addresses, each with a delivery time between 8 and 20 seconds.
- Each truck connects on its own port, 9997, 9998 or 9999.
- A truck says `free` when it wants work. The server sends it an address and a time, and the truck says `busy` until that time is up.
- The server uses `select` to listen to all three trucks at once, without threads.

## Run it

The log is saved to a folder on my old laptop, so first change that path near the top of `TCR2.py`. Then start the server and the three trucks in separate terminals:

```bash
python TCR2.py
python client11.py
python client12.py
python client13.py
```

`Experiment.py` is an earlier version of the server.

## Known issue

A run can stop after a few deliveries. The trucks send `busy` over and over with nothing between the messages, so a `free` can arrive stuck to the end of one and be missed.
