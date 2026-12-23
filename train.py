"""Draws the header of this README by training a small agent on it.

The world is a grid and the letters of NOZEL are walls. The agent starts on the
left and gets a reward of 1 for reaching the right. Nothing tells it where the
exit is: it learns with tabular Q-learning, and everything in the animation
(step counts, colours, routes) comes from this run.

    python3 train.py      # standard library only, rewrites header-*.svg
"""
import random
from collections import deque

LETTERS = {
    "N": ["##...##", "###..##", "###..##", "####.##", "##.####", "##..###", "##..###", "##...##", "##...##"],
    "O": [".#####.", "#######", "##...##", "##...##", "##...##", "##...##", "##...##", "#######", ".#####."],
    "Z": ["#######", "#######", "....##.", "...##..", "..##...", ".##....", "##.....", "#######", "#######"],
    "E": ["#######", "#######", "##.....", "##.....", "#####..", "##.....", "##.....", "#######", "#######"],
    "L": ["##.....", "##.....", "##.....", "##.....", "##.....", "##.....", "##.....", "#######", "#######"],
}
WORD = "NOZEL"
ROWS, MARGIN, GAP = 12, 4, 2
COLS = 2 * MARGIN + 7 * len(WORD) + GAP * (len(WORD) - 1)

# Letters hang from the ceiling and stand on the floor in turn, so the only way
# through is to weave: under N, over O, under Z, over E, under L.
walls = set()
for i, letter in enumerate(WORD):
    top = 0 if i % 2 == 0 else ROWS - 9
    left = MARGIN + i * (7 + GAP)
    for r, line in enumerate(LETTERS[letter]):
        walls |= {(left + c, top + r) for c, ch in enumerate(line) if ch == "#"}

START, GOAL = (1, 5), (COLS - 2, 5)
MOVES = [(1, 0), (0, 1), (-1, 0), (0, -1)]
ALPHA, GAMMA, EPSILON = 0.5, 0.97, 0.2
EPISODES = 2000
SHOWN = [1, 5, 20, 60, 150, EPISODES]  # episodes that get a frame


def step(state, move):
    """One move. Walking into a wall or the edge leaves the agent in place."""
    x, y = state[0] + move[0], state[1] + move[1]
    blocked = (x, y) in walls or not (0 <= x < COLS and 0 <= y < ROWS)
    return state if blocked else (x, y)


def best(q, state, rng):
    values = q.setdefault(state, [0.0] * 4)
    top = max(values)
    return rng.choice([a for a in range(4) if values[a] == top])


def train(seed):
    rng, q, frames = random.Random(seed), {}, {}
    for episode in range(1, EPISODES + 1):
        state, path = START, [START]
        while state != GOAL:
            a = rng.randrange(4) if rng.random() < EPSILON else best(q, state, rng)
            after = step(state, MOVES[a])
            future = 0 if after == GOAL else max(q.setdefault(after, [0.0] * 4))
            reward = 1 if after == GOAL else 0
            q[state][a] += ALPHA * (reward + GAMMA * future - q[state][a])
            state = after
            path.append(state)
        if episode in SHOWN:
            value = {s: max(v) for s, v in q.items() if max(v) > 0}
            frames[episode] = (path, value)
    return q, frames


def greedy(q, limit=1000):
    """Follow the learned policy with no exploration."""
    rng, state, path = random.Random(0), START, [START]
    while state != GOAL and len(path) < limit:
        state = step(state, MOVES[best(q, state, rng)])
        path.append(state)
    return path


def shortest():
    """Breadth-first search, to check the agent's answer."""
    queue, seen = deque([(START, 0)]), {START}
    while queue:
        state, d = queue.popleft()
        if state == GOAL:
            return d
        for move in MOVES:
            after = step(state, move)
            if after not in seen:
                seen.add(after)
                queue.append((after, d + 1))


# ---------------------------------------------------------------- drawing

CELL, SIZE = 20, 17
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL + 56
LOOP = 20  # seconds
THEMES = {
    "dark": dict(empty="#1c1f24", wall="#f0f6fc", text="#f0f6fc", agent="#ffffff", ring="#0d1117",
                 heat=["#43201a", "#75301f", "#a93f25", "#d9512f", "#ff7a59"]),
    "light": dict(empty="#eff1f3", wall="#1f2328", text="#1f2328", agent="#1f2328", ring="#ffffff",
                  heat=["#fde3dc", "#fbc3b5", "#f79a83", "#f2714f", "#dd4a26"]),
}


def cells(positions):
    """Many squares as one path, which keeps the file small."""
    return "".join(f"M{x*CELL+1} {y*CELL+1}h{SIZE}v{SIZE}h-{SIZE}z" for x, y in sorted(positions))


def route(path):
    """The visited cells as a line through their centres."""
    points = [p for i, p in enumerate(path) if i == 0 or p != path[i - 1]]
    c = CELL // 2
    line = f"M{points[0][0]*CELL+c} {points[0][1]*CELL+c}"
    for (ax, ay), (bx, by) in zip(points, points[1:]):
        line += f"h{(bx-ax)*CELL}" if bx != ax else f"v{(by-ay)*CELL}"
    # A hair short of the end, where browsers stop drawing the agent's dot.
    return line, (len(points) - 1) * CELL - 0.5


def level(value):
    """Colour step 0-4. Value falls by GAMMA per step from the goal."""
    from math import log
    distance = log(value) / log(GAMMA)
    return max(0, 4 - int(distance / 17))


def draw(theme, frames, final):
    t = THEMES[theme]
    open_cells = {(x, y) for x in range(COLS) for y in range(ROWS)} - walls
    first_line, first_len = route(frames[1][0][:FIRST_STEPS])
    last_line, last_len = route(final)

    # Timeline in seconds: wander, learn, then walk the learned route.
    wander, learn, frame = 5.0, 5.4, 1.4
    starts = {ep: learn + i * frame for i, ep in enumerate(SHOWN[1:])}
    walk = learn + frame * len(SHOWN[1:])
    walk_end, fade = walk + 4.2, LOOP - 0.6
    pc = lambda s: f"{100 * s / LOOP:.2f}%"

    css, body = [], []

    def show(name, start, end, soft=0.35):
        a = "" if start == 0 else f"0%,{pc(start)}{{opacity:0}}"
        first = "0%," if start == 0 else ""
        css.append(f"@keyframes {name}{{{a}{first}{pc(start + soft)},{pc(end)}{{opacity:1}}"
                   f"{pc(min(end + soft, LOOP))},100%{{opacity:0}}}}")
        css.append(f".{name}{{animation:{name} {LOOP}s linear infinite}}")

    body.append(f'<path fill="{t["empty"]}" d="{cells(open_cells)}"/>')
    for i, ep in enumerate(SHOWN[1:]):
        # Each frame stays under the next one, so the colour only ever grows.
        final_frame = ep == SHOWN[-1]
        show(f"v{i}", starts[ep], fade if final_frame else starts[SHOWN[i + 2]] + 0.35)
        groups = {}
        for s, v in frames[ep][1].items():
            groups.setdefault(level(v), []).append(s)
        paths = "".join(f'<path fill="{t["heat"][k]}" d="{cells(g)}"/>' for k, g in sorted(groups.items()))
        body.append(f'<g class="v{i}{"" if final_frame else " o"}">{paths}</g>')
    body.append(f'<path fill="{t["wall"]}" d="{cells(walls)}"/>')

    gx, gy = GOAL[0] * CELL, GOAL[1] * CELL
    body.append(f'<path fill="{t["ring"]}" d="{cells([GOAL])}"/><rect x="{gx+2.5}" y="{gy+2.5}" width="14" '
                f'height="14" fill="none" stroke="{t["heat"][4]}" stroke-width="3"/>')

    # The agent is a zero-length dash with round caps, moved along the route.
    def agent(name, line, length, start, end, until, trail):
        css.append(f"@keyframes {name}{{0%,{pc(start)}{{stroke-dashoffset:0}}"
                   f"{pc(end)},100%{{stroke-dashoffset:-{length}}}}}")
        css.append(f".{name}{{stroke-dasharray:0 {length + 50};animation:{name} {LOOP}s linear infinite}}")
        css.append(f"@keyframes {name}t{{0%,{pc(start)}{{stroke-dashoffset:{length}}}"
                   f"{pc(end)},100%{{stroke-dashoffset:0}}}}")
        css.append(f".{name}t{{stroke-dasharray:{length} {length};animation:{name}t {LOOP}s linear infinite}}")
        show(f"{name}g", start, until, 0.2)
        body.append(
            f'<g class="{name}g{" o" if name == "a" else ""}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<path class="{name}t" d="{line}" stroke="{t["agent"]}" stroke-width="{trail[0]}" stroke-opacity="{trail[1]}"/>'
            f'<path class="{name}" d="{line}" stroke="{t["ring"]}" stroke-width="22"/>'
            f'<path class="{name}" d="{line}" stroke="{t["agent"]}" stroke-width="15"/></g>')

    agent("a", first_line, first_len, 0, wander, wander, (3, 0.3))
    agent("b", last_line, last_len, walk, walk_end, fade, (4, 0.95))

    # Captions
    y = ROWS * CELL + 38
    def caption(name, start, end, left, right, last=False):
        show(name, start, end, 0.15)
        body.append(f'<g class="{name}{"" if last else " o"}"><text x="1" y="{y}">{left}</text>'
                    f'<text x="{WIDTH - 3}" y="{y}" text-anchor="end">{right}</text></g>')

    steps = lambda ep: len(frames[ep][0]) - 1
    caption("c0", 0, learn - 0.15, "Episode 1: no idea where the exit is", f"{steps(1):,} steps to get out")
    for i, ep in enumerate(SHOWN[1:-1]):
        caption(f"c{i+1}", starts[ep], starts[SHOWN[i + 2]] - 0.15, f"Episode {ep}: learning which cells lead out",
                f"{steps(ep):,} steps")
    caption("c9", starts[EPISODES], fade, f"Episode {EPISODES:,}: trained", f"{len(final) - 1} steps, the shortest route", True)

    css.append(f"text{{font:600 21px -apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif;fill:{t['text']}}}")
    # Without motion: the trained agent, standing at the exit.
    css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}.o{opacity:0}"
               f".b{{stroke-dashoffset:-{last_len}}}}}")
    label = (f"The name NOZEL as a maze. A learning agent needs {steps(1):,} steps to cross it "
             f"at first and {len(final) - 1} after {EPISODES:,} tries.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="{label}">'
            f'<title>{label}</title><style>{"".join(css)}</style>{"".join(body)}</svg>\n')


FIRST_STEPS = 700  # only the start of episode 1 is drawn; the full walk is far too long

if __name__ == "__main__":
    q, frames = train(seed=1337)
    final = greedy(q)
    print({ep: len(frames[ep][0]) - 1 for ep in SHOWN}, "greedy", len(final) - 1, "shortest", shortest())
    assert len(final) - 1 == shortest(), "the agent has not found the shortest route yet"
    for theme in THEMES:
        with open(f"header-{theme}.svg", "w") as f:
            f.write(draw(theme, frames, final))
