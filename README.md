# Route Replay

Compare pedestrian queues on a fictional campus as 300 students leave through one exit or split between two exits.

[Try the live replay](https://sreeganesh08.github.io/route-replay/).

## Run the visual replay

With Python 3.10 or newer, run:

```sh
python simulation.py --html route-replay.html
```

Open `route-replay.html` in a browser. Play, pause, restart, or scrub both maps together. Change the crowd size or close the second exit to recompute the queues immediately. The comparison uses a 60/40 split when both exits are open. The dots represent groups of students and the exit labels show current queues.

Run `python simulation.py` for the text summary. No third-party dependencies are required.

## Model assumptions

Everyone starts walking at once. Each route has a fixed walking time and an independent exit that serves a fixed number of people per second. The peak queue is measured just before each second's exit service. The fictional layout and capacities are illustrative. The model does not account for changing walking speeds, shared walkways, or people switching routes.
