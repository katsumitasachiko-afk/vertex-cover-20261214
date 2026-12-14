"""Exact minimum vertex cover: reductions, matching, and colour-bounded search."""

import os
import sys


def clique_mis(adj, mask):
    """Maximum independent set via maximum clique in the induced complement."""
    vertices = []
    todo = mask
    while todo:
        bit = todo & -todo
        todo ^= bit
        vertices.append(bit.bit_length() - 1)
    size = len(vertices)
    degrees = [(adj[v] & mask).bit_count() for v in vertices]
    if sum(degrees) >= 6 * size:
        # Preserve labels: one bounded complement operation per vertex.
        full = mask
        comp = [mask & ~(row | (1 << i)) for i, row in enumerate(adj)]
    else:
        # On sparse cores the degree order repays its relabelling cost.
        vertices.sort(key=lambda v: (adj[v] & mask).bit_count())
        full = (1 << size) - 1
        comp = [0] * size
        for i, v in enumerate(vertices):
            row = 0
            for j, w in enumerate(vertices):
                if i != j and not (adj[v] >> w & 1):
                    row |= 1 << j
            comp[i] = row

    best = 0

    def expand(candidates, depth):
        nonlocal best
        order = []
        bounds = []
        remaining = candidates
        colour = 0
        while remaining:
            colour += 1
            available = remaining
            while available:
                bit = available & -available
                v = bit.bit_length() - 1
                remaining ^= bit
                available ^= bit
                available &= ~comp[v]
                order.append(v)
                bounds.append(colour)
        for k in range(len(order) - 1, -1, -1):
            if depth + bounds[k] <= best:
                return
            v = order[k]
            following = candidates & comp[v]
            if following:
                expand(following, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            candidates ^= 1 << v

    expand(full, 0)
    return best


def bipartite_cover(adj, component):
    """Return matching size, or -1 when the component is not bipartite."""
    first = component & -component
    left = first
    right = 0
    frontier = first
    side = 0
    while frontier:
        neighbors = 0
        scan = frontier
        while scan:
            bit = scan & -scan
            scan ^= bit
            neighbors |= adj[bit.bit_length() - 1] & component
        if side == 0:
            if neighbors & left:
                return -1
            frontier = neighbors & ~right
            right |= frontier
        else:
            if neighbors & right:
                return -1
            frontier = neighbors & ~left
            left |= frontier
        side ^= 1
    if left.bit_count() > right.bit_count():
        left, right = right, left
    match = [-1] * len(adj)
    seen = 0

    def augment(v):
        nonlocal seen
        candidates = adj[v] & right & ~seen
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            if seen & bit:
                continue
            seen |= bit
            w = bit.bit_length() - 1
            if match[w] < 0 or augment(match[w]):
                match[w] = v
                return True
        return False

    answer = 0
    while left:
        bit = left & -left
        left ^= bit
        seen = 0
        if augment(bit.bit_length() - 1):
            answer += 1
    return answer


def minimum_cover(adj):
    active = (1 << len(adj)) - 1
    answer = 0
    # A leaf can always be covered by its neighbour in some minimum cover.
    while True:
        scan = active
        changed = False
        while scan:
            bit = scan & -scan
            scan ^= bit
            neighbors = adj[bit.bit_length() - 1] & active
            if not neighbors:
                active ^= bit
            elif not (neighbors & (neighbors - 1)):
                active &= ~(bit | neighbors)
                answer += 1
                changed = True
                break
        if not changed:
            break
    while active:
        frontier = active & -active
        component = 0
        while frontier:
            component |= frontier
            active &= ~frontier
            neighbors = 0
            scan = frontier
            while scan:
                bit = scan & -scan
                scan ^= bit
                neighbors |= adj[bit.bit_length() - 1]
            frontier = neighbors & active
        matching = bipartite_cover(adj, component)
        if matching >= 0:
            answer += matching
        else:
            answer += component.bit_count() - clique_mis(adj, component)
    return answer


def solve(data):
    numbers = iter(map(int, data.split()))
    count = next(numbers)
    answers = []
    for _ in range(count):
        n = next(numbers)
        m = next(numbers)
        adj = [0] * n
        for _ in range(m):
            u = next(numbers)
            v = next(numbers)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(minimum_cover(adj)))
    return ('\n'.join(answers) + '\n').encode('ascii')


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    try:
        names = sorted(name for name in os.listdir(input_dir) if name.endswith('.in'))
    except FileNotFoundError:
        names = []
    if names:
        os.makedirs(output_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(input_dir, name), 'rb') as source:
                result = solve(source.read())
            destination = os.path.join(output_dir, name[:-3] + '.out')
            with open(destination, 'wb') as target:
                target.write(result)
            os.chmod(destination, 0o644)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))


if __name__ == '__main__':
    main()
