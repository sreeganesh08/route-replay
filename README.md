# Route Replay

Route Replay explores how exit capacity changes pedestrian queues on a fictional campus. The first prototype compares 300 people using one exit with the same crowd split across two exits.

## Run the prototype

Use Python 3.10 or newer. The simulation uses only the standard library.

```sh
python simulation.py
```

The script reports how long it takes everyone to clear the exits and the largest combined queue before exit service. The simulation also returns per-second queue sizes and cumulative exit counts for a future browser replay.

## Model assumptions

Everyone starts walking at the same time. Each route has a fixed walking time and each exit serves a fixed number of people per second. The model does not account for changing walking speeds, shared walkways, or people switching routes. The campus and capacity values are illustrative.
