"""Compare two exit layouts on a fictional campus."""

def simulate(routes):
    """Return elapsed seconds, peak queue, and one frame per second.

    Each route is (people, walking seconds, exit capacity per second).
    All people leave at once. Routes have independent exit queues.
    """
    routes = tuple(routes)
    if not routes or any(
        people < 0 or walk < 1 or capacity < 1
        for people, walk, capacity in routes
    ):
        raise ValueError("Supply routes with nonnegative crowds and positive times and capacities")

    queues = [0] * len(routes)
    total = sum(people for people, _, _ in routes)
    exited = peak = second = 0
    frames = []
    while exited < total:
        second += 1
        for index, (people, walk, _) in enumerate(routes):
            if second == walk:
                queues[index] += people

        waiting = sum(queues)
        peak = max(peak, waiting)
        for index, (_, _, capacity) in enumerate(routes):
            served = min(queues[index], capacity)
            queues[index] -= served
            exited += served

        frames.append({
            "second": second,
            "waiting_before_service": waiting,
            "exit_queues": tuple(queues),
            "exited": exited,
        })
    return second, peak, frames


SCENARIOS = {
    "Main exit only": [(300, 20, 5)],
    "Second exit open": [(180, 20, 5), (120, 28, 4)],
}


def render_html():
    import json
    from pathlib import Path

    replays = []
    for name, routes in SCENARIOS.items():
        seconds, peak, frames = simulate(routes)
        replays.append(dict(name=name, routes=routes, seconds=seconds, peak=peak,
                            frames=frames))
    template = Path(__file__).with_name("replay.html").read_text(encoding="utf-8")
    return template.replace("__REPLAY_DATA__", json.dumps(replays))


if __name__ == "__main__":
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser()
    parser.add_argument("--html", type=Path, help="Write a standalone browser replay")
    args = parser.parse_args()
    if args.html:
        args.html.write_text(render_html(), encoding="utf-8")
    else:
        for name, routes in SCENARIOS.items():
            seconds, peak, _ = simulate(routes)
            print(f"{name}: {seconds}s to clear, {peak} people in the peak queue")
