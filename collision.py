import collections
from constants import RADIUS


def get_collisions(particles, left, top):
    cell = RADIUS * 2 + 2
    grid = collections.defaultdict(list)
    for p in particles:
        cx = int((p.x - left) // cell)
        cy = int((p.y - top) // cell)
        grid[(cx, cy)].append(p)

    pairs = []
    seen = set()
    for (cx, cy), cell_parts in grid.items():
        neighbours = []
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                neighbours.extend(grid.get((cx + dx, cy + dy), []))
        for a in cell_parts:
            for b in neighbours:
                if a is b:
                    continue
                key = (id(a), id(b)) if id(a) < id(b) else (id(b), id(a))
                if key in seen:
                    continue
                seen.add(key)
                dx = a.x - b.x
                dy = a.y - b.y
                if dx * dx + dy * dy < (2 * RADIUS) ** 2:
                    pairs.append((a, b))
    return pairs
