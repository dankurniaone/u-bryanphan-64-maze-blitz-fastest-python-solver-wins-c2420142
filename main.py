import os
import sys

WALL = 35  # ord('#')


def greedy(grid, W, s, e, manhattan, budget):
    """Depth-first dive toward E, most promising neighbour first.

    Returns the path length only when it equals the Manhattan distance,
    which proves it optimal; anything longer (or no path within the
    step budget) returns -1 and the caller falls back to BFS.
    """
    seen = bytearray(len(grid))
    seen[s] = 1
    stack = [s]
    er, ec = divmod(e, W)
    steps = 0
    while stack:
        u = stack[-1]
        if u == e:
            d = len(stack) - 1
            return d if d == manhattan else -1
        steps += 1
        if steps > budget:
            return -1
        r, c = divmod(u, W)
        dr = er - r
        dc = ec - c
        if dr > 0:
            r1, r2 = u + W, u - W
        else:
            r1, r2 = u - W, u + W
        if dc > 0:
            c1, c2 = u + 1, u - 1
        else:
            c1, c2 = u - 1, u + 1
        # improving moves first: when dr is 0 the row step does not
        # shorten the path, so the column step must come first
        cand = (c1, r1, c2, r2) if dr == 0 else (r1, c1, r2, c2)
        for v in cand:
            if grid[v] != WALL and not seen[v]:
                seen[v] = 1
                stack.append(v)
                break
        else:
            stack.pop()
    return -1


def solve_one(grid, W, s, e):
    """Shortest 4-dir path from s to e on a flat wall-padded grid.

    Bidirectional BFS. dist holds 0 for unvisited, +(depth+1) for nodes
    reached from S, -(depth+1) for nodes reached from E. The two searches
    meet in the middle: open grids cost about half the cells of a plain
    BFS, and a pocket that shuts E in ends as soon as the small side is
    exhausted instead of flooding the whole open area.
    """
    n = len(grid)
    sr, sc = divmod(s, W)
    er, ec = divmod(e, W)
    manhattan = abs(sr - er) + abs(sc - ec)
    if manhattan == 1:
        # S and E next to each other: the step between them is always open
        return 1
    if grid.count(WALL) * 10 <= n * 3:
        g = greedy(grid, W, s, e, manhattan, 3 * manhattan + 64)
        if g >= 0:
            return g
    dist = [0] * n
    dist[s] = 1
    dist[e] = -1
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    best = 1 << 30
    while fa and fb:
        if len(fa) == 1:
            # chain walk: a 1-wide corridor needs no layer machinery.
            # Depths stay exact (grid is bipartite, so no shortcut can
            # reach a walked node sooner than the chain does).
            u = fa[0]
            while True:
                cnt = 0
                nxt = -1
                v = u - 1
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        cnt += 1
                        nxt = v
                elif d < 0:
                    t = da - d
                    if t < best:
                        best = t
                v = u + 1
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        cnt += 1
                        nxt = v
                elif d < 0:
                    t = da - d
                    if t < best:
                        best = t
                v = u - W
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        cnt += 1
                        nxt = v
                elif d < 0:
                    t = da - d
                    if t < best:
                        best = t
                v = u + W
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        cnt += 1
                        nxt = v
                elif d < 0:
                    t = da - d
                    if t < best:
                        best = t
                if best == 1 or da + db >= best:
                    return best
                if cnt == 1:
                    dist[nxt] = da + 2
                    da += 1
                    u = nxt
                elif cnt == 0:
                    fa = []
                    break
                else:
                    # branch: u stays the frontier (fa must follow the
                    # walk, it still holds the node the walk started from)
                    fa = [u]
                    break
            if not fa:
                break
            # fa is [u]: fall through to the normal expansion
        if len(fa) <= len(fb):
            # expand one layer from S
            na = []
            ap = na.append
            nd = da + 2
            for u in fa:
                v = u - 1
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        dist[v] = nd
                        ap(v)
                elif d < 0:
                    t = da - d
                    if t < best:
                        best = t
                v = u + 1
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        dist[v] = nd
                        ap(v)
                elif d < 0:
                    t = da - d
                    if t < best:
                        best = t
                v = u - W
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        dist[v] = nd
                        ap(v)
                elif d < 0:
                    t = da - d
                    if t < best:
                        best = t
                v = u + W
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        dist[v] = nd
                        ap(v)
                elif d < 0:
                    t = da - d
                    if t < best:
                        best = t
            fa = na
            da += 1
            if best == 1 or da + db >= best:
                return best
        else:
            if len(fb) == 1:
                # chain walk from E, mirror of the S-side walk
                u = fb[0]
                while True:
                    cnt = 0
                    nxt = -1
                    v = u - 1
                    d = dist[v]
                    if d == 0:
                        if grid[v] != WALL:
                            cnt += 1
                            nxt = v
                    elif d > 0:
                        t = db + d
                        if t < best:
                            best = t
                    v = u + 1
                    d = dist[v]
                    if d == 0:
                        if grid[v] != WALL:
                            cnt += 1
                            nxt = v
                    elif d > 0:
                        t = db + d
                        if t < best:
                            best = t
                    v = u - W
                    d = dist[v]
                    if d == 0:
                        if grid[v] != WALL:
                            cnt += 1
                            nxt = v
                    elif d > 0:
                        t = db + d
                        if t < best:
                            best = t
                    v = u + W
                    d = dist[v]
                    if d == 0:
                        if grid[v] != WALL:
                            cnt += 1
                            nxt = v
                    elif d > 0:
                        t = db + d
                        if t < best:
                            best = t
                    if best == 1 or da + db >= best:
                        return best
                    if cnt == 1:
                        dist[nxt] = -db - 2
                        db += 1
                        u = nxt
                    elif cnt == 0:
                        fb = []
                        break
                    else:
                        # branch: u stays the frontier
                        fb = [u]
                        break
                if not fb:
                    break
            # expand one layer from E
            nb = []
            ap = nb.append
            nd = -db - 2
            for u in fb:
                v = u - 1
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        dist[v] = nd
                        ap(v)
                elif d > 0:
                    t = db + d
                    if t < best:
                        best = t
                v = u + 1
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        dist[v] = nd
                        ap(v)
                elif d > 0:
                    t = db + d
                    if t < best:
                        best = t
                v = u - W
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        dist[v] = nd
                        ap(v)
                elif d > 0:
                    t = db + d
                    if t < best:
                        best = t
                v = u + W
                d = dist[v]
                if d == 0:
                    if grid[v] != WALL:
                        dist[v] = nd
                        ap(v)
                elif d > 0:
                    t = db + d
                    if t < best:
                        best = t
            fb = nb
            db += 1
            if best == 1 or da + db >= best:
                return best
    return best if best != 1 << 30 else -1


def solve_all(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        r, c = lines[pos].split()
        r = int(r)
        c = int(c)
        pos += 1
        w = c + 2
        grid = bytearray(b"#" * (w * (r + 2)))
        for i in range(r):
            row = lines[pos]
            pos += 1
            grid[(i + 1) * w + 1:(i + 1) * w + 1 + c] = row
        s = grid.find(83)  # 'S'
        e = grid.find(69)  # 'E'
        out.append(b"%d\n" % solve_one(bytes(grid), w, s, e))
    return b"".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    in_path = None
    out_path = None
    if in_dir:
        try:
            names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
        except OSError:
            names = []
        if names:
            in_path = os.path.join(in_dir, names[0])
            if out_dir:
                out_path = os.path.join(out_dir, names[0][:-3] + ".out")
    if in_path is None and os.path.isdir("/input"):
        try:
            names = [f for f in os.listdir("/input") if f.endswith(".in")]
        except OSError:
            names = []
        if names:
            in_path = os.path.join("/input", names[0])
            out_path = os.path.join("/output", names[0][:-3] + ".out")
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        result = solve_all(data)
        if out_path is not None:
            d = os.path.dirname(out_path)
            if d:
                os.makedirs(d, exist_ok=True)
            with open(out_path, "wb") as f:
                f.write(result)
        else:
            sys.stdout.buffer.write(result)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(solve_all(data))


if __name__ == "__main__":
    main()
