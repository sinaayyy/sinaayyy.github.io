"""Animated SVG of a report graph that grows with a force-directed layout, like Obsidian's graph view.

The physics is simulated here, once; the SVG replays the recorded positions with SMIL and loops.
usage, from the repository root:
    python tools/make_graph_svg.py images/portfolio/obsidian-reporter.svg [debug.png]

Speed: FPS (lower is slower). Zoom: the two margins in the "Fit" block. Projects, sizes and
colours: PROJECT_DEFS. The optional debug.png shows the final layout (needs Pillow).
"""
import math
import random
import sys

OUT = sys.argv[1]
DEBUG = sys.argv[2] if len(sys.argv) > 2 else None
random.seed(11)

W, H = 800, 450
FPS = 4                 # frames played per second (lower = slower growth)
STEPS_PER_FRAME = 5     # simulation steps between two frames
ADD_EVERY = 2           # simulation steps between two additions
SETTLE_STEPS = 95       # steps after the last addition
HOLD = 4.0              # seconds the finished graph stays still
FADE = 0.9              # seconds to dissolve
GAP = 0.25              # seconds before the loop restarts (the dashboard stays on screen)

DASH_COLOR = "#2b2d2c"
RADIUS = {"dash": 8.5, "project": 7.5, "month": 5, "week": 6, "day": 3.6}
REST = {("dash", "project"): 118, ("project", "month"): 30, ("project", "week"): 56,
        ("month", "week"): 50, ("week", "day"): 25}
STIFF = {("dash", "project"): 0.05, ("project", "month"): 0.08, ("project", "week"): 0.07,
         ("month", "week"): 0.015, ("week", "day"): 0.11}
CHARGE = {"dash": 5200, "project": 3000, "month": 600, "week": 1300, "day": 330}

# name, base colour, daily notes per week (0 = no report that week): projects of very different sizes
PROJECT_DEFS = [
    ("ProjectAlpha", "#0d6a5d", [5, 5, 4, 5, 3]),
    ("ProjectBeta", "#e4572e", [0, 4, 3, 5, 0]),
    ("ProjectGamma", "#7b4bb7", [0, 0, 3, 0, 0]),
    ("ProjectDelta", "#c98a00", [5, 4, 5, 4, 0]),
    ("ProjectEpsilon", "#2f6fd0", [0, 0, 0, 2, 1]),
    ("ProjectZeta", "#d6457a", [5, 2, 0, 4, 0]),
    ("ProjectEta", "#4c9a2a", [0, 3, 0, 0, 2]),
]
PROJECTS = [d[0] for d in PROJECT_DEFS]
WEEKS = 5
DAYS = {i: d[2] for i, d in enumerate(PROJECT_DEFS)}


def mix(colour, other, amount):
    a = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(other[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * amount) for x, y in zip(a, b))


def colour_of(node):
    kind = kinds[node]
    if kind == "dash":
        return DASH_COLOR
    base = PROJECT_DEFS[int(node[1:].split("w")[0].split("d")[0]) if node[0] == "p" else int(node[1:])][1]
    return {"project": mix(base, "#000000", 0.35), "month": mix(base, "#000000", 0.15),
            "week": base, "day": mix(base, "#ffffff", 0.42)}[kind]

# ---- what gets added, in time order: a node with the edges that attach it -------------
kinds, labels, parents = {}, {}, {}
additions = []          # (node id, [edges to existing nodes])


def add(node, kind, parent=None, extra=(), label=""):
    kinds[node], labels[node], parents[node] = kind, label, parent
    edges = [(parent, node)] if parent else []
    edges += [(other, node) for other in extra]
    additions.append((node, edges))


add("dash", "dash", label="Dashboard")
for p, name in enumerate(PROJECTS):
    add("p%d" % p, "project", "dash", label=name)
for p in range(len(PROJECTS)):
    add("m%d" % p, "month", "p%d" % p)
for w in range(WEEKS):
    for p in range(len(PROJECTS)):
        if DAYS[p][w]:
            add("p%dw%d" % (p, w), "week", "p%d" % p, extra=["m%d" % p])
    for d in range(5):                       # the days of the week, across all projects
        for p in range(len(PROJECTS)):
            if d < DAYS[p][w]:
                add("p%dw%dd%d" % (p, w, d), "day", "p%dw%d" % (p, w))

# ---- simulation -------------------------------------------------------------------------
pos, vel, born = {}, {}, {}
edges_live = []
frames = []             # list of {node: (x, y)} snapshots
edge_born = {}


def step():
    ids = list(pos)
    force = {n: [0.0, 0.0] for n in ids}
    for i, a in enumerate(ids):
        ax, ay = pos[a]
        for b in ids[i + 1:]:
            dx, dy = ax - pos[b][0], ay - pos[b][1]
            d2 = dx * dx + dy * dy
            if d2 < 1:
                dx, dy = random.uniform(-1, 1), random.uniform(-1, 1)
                d2 = dx * dx + dy * dy + 0.5
            d = math.sqrt(d2)
            f = math.sqrt(CHARGE[kinds[a]] * CHARGE[kinds[b]]) / max(d2, 60)
            fx, fy = f * dx / d, f * dy / d
            force[a][0] += fx; force[a][1] += fy
            force[b][0] -= fx; force[b][1] -= fy
    for a, b in edges_live:
        key = (kinds[a], kinds[b])
        dx, dy = pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]
        d = math.sqrt(dx * dx + dy * dy) or 0.01
        f = STIFF[key] * (d - REST[key])
        fx, fy = f * dx / d, f * dy / d
        force[a][0] += fx; force[a][1] += fy
        force[b][0] -= fx; force[b][1] -= fy
    for n in ids:
        if n == "dash":
            continue
        x, y = pos[n]
        force[n][0] += (W / 2 - x) * 0.0040         # weak pull to the centre, stronger vertically
        force[n][1] += (H / 2 - y) * 0.0150
        vx = (vel[n][0] + force[n][0]) * 0.80
        vy = (vel[n][1] + force[n][1]) * 0.80
        speed = math.sqrt(vx * vx + vy * vy)
        if speed > 9:
            vx, vy = vx * 9 / speed, vy * 9 / speed
        x, y = x + vx, y + vy
        margin_x, margin_top, margin_bottom = 26, 20, 30
        if x < margin_x: x, vx = margin_x, 0
        if x > W - margin_x: x, vx = W - margin_x, 0
        if y < margin_top: y, vy = margin_top, 0
        if y > H - margin_bottom: y, vy = H - margin_bottom, 0
        pos[n], vel[n] = (x, y), (vx, vy)


total_steps = len(additions) * ADD_EVERY + SETTLE_STEPS
queue = list(additions)
for s in range(total_steps):
    if queue and s % ADD_EVERY == 0:
        node, edges = queue.pop(0)
        if parents[node]:
            px, py = pos[parents[node]]
            pos[node] = (px + random.uniform(-2, 2), py + random.uniform(-2, 2))
        else:
            pos[node] = (W / 2, H / 2)
        vel[node] = (0.0, 0.0)
        born[node] = len(frames)
        for e in edges:
            edges_live.append(e)
            edge_born[e] = len(frames)
    step()
    if s % STEPS_PER_FRAME == STEPS_PER_FRAME - 1:
        frames.append(dict(pos))

last = len(frames) - 1
# Fit: stretch the whole recording around the dashboard so the final layout fills the frame.
fx = [p[0] for p in frames[last].values()]; fy = [p[1] for p in frames[last].values()]
dash_x, dash_y = frames[last]["dash"]
half_w = max(max(fx) - dash_x, dash_x - min(fx)); half_h = max(max(fy) - dash_y, dash_y - min(fy))
sx = min(1.7, (W - 250) / (2 * half_w))
sy = min(1.9, (H - 150) / (2 * half_h))
frames = [{n: (W / 2 + (x - dash_x) * sx, (H - 12) / 2 + (y - dash_y) * sy) for n, (x, y) in f.items()} for f in frames]

hold_f, fade_f, gap_f = round(HOLD * FPS), max(2, round(FADE * FPS)), max(1, round(GAP * FPS))
total = len(frames) + hold_f + fade_f + gap_f        # number of frame intervals in one loop
cycle = total / FPS
build_seconds = len(frames) / FPS
final = frames[last]
LOOP = 'dur="%.2fs" repeatCount="indefinite"' % cycle

# ---- SVG: every animation has the same duration and repeats, so they stay in step ----------


def series(node, axis, start, offset=0.0):
    out = []
    for k in range(total + 1):
        x, y = frames[min(max(k, start), last)][node]
        out.append("%d" % round((x if axis == 0 else y) + offset))
    return ";".join(out)


def moving(attr, node, axis, start, offset=0.0):
    return '<animate attributeName="%s" %s values="%s"/>' % (attr, LOOP, series(node, axis, start, offset))


def visible(start):
    if start == 0:
        return ""
    return '<animate attributeName="opacity" %s calcMode="discrete" values="0;1" keyTimes="0;%.4f"/>' % (LOOP, start / total)


def opacity_attr(start):
    return "" if start == 0 else ' opacity="0"'


anim_edges, anim_nodes, anim_labels, static, pinned = [], [], [], [], []
for (a, b), start in edge_born.items():
    x1, y1 = frames[start][a]; x2, y2 = frames[start][b]
    anim_edges.append('<line%s x1="%d" y1="%d" x2="%d" y2="%d">%s%s%s%s%s</line>' % (
        opacity_attr(start), x1, y1, x2, y2, visible(start), moving("x1", a, 0, start), moving("y1", a, 1, start),
        moving("x2", b, 0, start), moving("y2", b, 1, start)))
    static.append('<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (final[a][0], final[a][1], final[b][0], final[b][1]))
for node, start in born.items():
    kind = kinds[node]
    r = RADIUS[kind]
    x, y = frames[start][node]
    dy = r + 13
    if node == "dash":                                  # always on screen, never animated
        pinned.append('<circle cx="%d" cy="%d" r="%s" fill="%s"/>' % (x, y, r, colour_of(node)))
        pinned.append('<text x="%d" y="%d">%s</text>' % (x, y + dy, labels[node]))
        continue
    t0 = start / total
    t1, t2 = min(t0 + 0.30 / cycle, 0.98), min(t0 + 0.60 / cycle, 0.99)
    if start == 0:
        pop = '<animate attributeName="r" %s values="0;%.1f;%s;%s" keyTimes="0;%.4f;%.4f;1"/>' % (LOOP, r * 1.6, r, r, t1, t2)
    else:
        pop = '<animate attributeName="r" %s values="0;0;%.1f;%s;%s" keyTimes="0;%.4f;%.4f;%.4f;1"/>' % (LOOP, r * 1.6, r, r, t0, t1, t2)
    anim_nodes.append('<circle%s cx="%d" cy="%d" r="%s" fill="%s">%s%s%s%s</circle>' % (
        opacity_attr(start), x, y, r, colour_of(node), visible(start), pop, moving("cx", node, 0, start), moving("cy", node, 1, start)))
    static.append('<circle cx="%d" cy="%d" r="%s" fill="%s"/>' % (final[node][0], final[node][1], r, colour_of(node)))
    if labels[node]:
        anim_labels.append('<text%s x="%d" y="%d">%s%s%s%s</text>' % (
            opacity_attr(start), x, y + dy, visible(start), moving("x", node, 0, start), moving("y", node, 1, start, dy), labels[node]))
        static.append('<text x="%d" y="%d">%s</text>' % (final[node][0], final[node][1] + dy, labels[node]))

fade_from = (len(frames) + hold_f) / total
fade_to = (len(frames) + hold_f + fade_f) / total
svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %(w)d %(h)d" role="img" aria-labelledby="t">
  <title id="t">A graph of report notes grows and rearranges itself: a dashboard, seven projects of different sizes, and for each one its month, weeks and daily notes</title>
  <style>
    line { stroke: #b9b9b9; stroke-width: 1; }
    text { font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; font-size: 11px; fill: #5f5f5f; text-anchor: middle; paint-order: stroke; stroke: #ffffff; stroke-width: 3px; }
    .still { display: none; }
    @media (prefers-reduced-motion: reduce) { .live { display: none; } .still { display: inline; } }
  </style>
  <rect width="%(w)d" height="%(h)d" fill="#ffffff"/>
  <g class="live">
    <animate attributeName="opacity" %(loop)s values="1;1;0;0" keyTimes="0;%(f1).4f;%(f2).4f;1"/>
    <g>%(edges)s</g>
    <g>%(nodes)s</g>
    <g>%(labels)s</g>
  </g>
  <g class="still">%(static)s</g>
  <g>%(pinned)s</g>
</svg>
""" % {"w": W, "h": H, "loop": LOOP, "f1": fade_from, "f2": fade_to,
       "edges": "\n".join(anim_edges), "nodes": "\n".join(anim_nodes), "labels": "\n".join(anim_labels),
       "static": "".join(static), "pinned": "".join(pinned)}
with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(svg)

xs = [p[0] for p in final.values()]; ys = [p[1] for p in final.values()]
ids = list(final)
closest = min(math.dist(final[a], final[b]) for i, a in enumerate(ids) for b in ids[i + 1:])
print("nodes %d | edges %d | frames %d | build %.1f s | cycle %.1f s | file %.0f KB" % (
    len(final), len(edge_born), len(frames), build_seconds, cycle, len(svg) / 1024))
print("final layout: x %.0f..%.0f | y %.0f..%.0f | closest pair %.1f px" % (min(xs), max(xs), min(ys), max(ys), closest))

if DEBUG:
    from PIL import Image, ImageDraw
    scale = 2
    for name, frame_index in (("", last), ("-mid", last // 2)):
        im = Image.new("RGB", (W * scale, H * scale), "white")
        draw = ImageDraw.Draw(im)
        snap = frames[frame_index]
        for (a, b), start in edge_born.items():
            if start <= frame_index:
                draw.line([snap[a][0] * scale, snap[a][1] * scale, snap[b][0] * scale, snap[b][1] * scale], fill="#b9b9b9", width=2)
        for node, start in born.items():
            if start <= frame_index:
                r = RADIUS[kinds[node]] * scale
                x, y = snap[node][0] * scale, snap[node][1] * scale
                draw.ellipse([x - r, y - r, x + r, y + r], fill=colour_of(node))
        im.save(DEBUG.replace(".png", name + ".png"))
