"""Shortest-path solver for the make.fun Maze bounty.

Each entry in a batch gives one maze.  The program returns the number of
moves in a shortest path from S to E, or -1 when E is unreachable.

The main search is a bidirectional BFS on two padded byte grids.  Cheap
exact shortcuts handle wall-free, wall-line-separated and clear L-shaped
routes first.  Mazes with at least half their cells blocked are dense enough
that a single-frontier BFS is usually cheaper.
"""

import os

_WALL_AND_CLOSED = bytes(0 if i == 35 else 1 for i in range(256))


def _shortcuts(flat, rows, cols, sr, sc, er, ec, walls):
    """Return a proven distance for easy cases, otherwise None."""
    manhattan = abs(sr - er) + abs(sc - ec)
    if walls == 0:
        return manhattan

    if walls * 10 < len(flat) * 3:
        # If either L-shaped Manhattan route is clear, it is shortest.
        lo, hi = (sc, ec) if sc < ec else (ec, sc)
        if flat.find(b"#", sr * cols + lo, sr * cols + hi + 1) < 0:
            lo, hi = (sr, er) if sr < er else (er, sr)
            if b"#" not in flat[lo * cols + ec:hi * cols + ec + 1:cols]:
                return manhattan
        lo, hi = (sr, er) if sr < er else (er, sr)
        if b"#" not in flat[lo * cols + sc:hi * cols + sc + 1:cols]:
            lo, hi = (sc, ec) if sc < ec else (ec, sc)
            if flat.find(b"#", er * cols + lo, er * cols + hi + 1) < 0:
                return manhattan

    # A completely walled row or column strictly between S and E disconnects them.
    if len(flat) >= 4096 and walls * 10 < len(flat):
        if sr != er:
            top, bottom = (sr, er) if sr < er else (er, sr)
            for r in range(top + 1, bottom):
                off = r * cols
                if flat.count(b"#", off, off + cols) == cols:
                    return -1
        if sc != ec:
            left, right = (sc, ec) if sc < ec else (ec, sc)
            limit = cols * rows
            for c in range(left + 1, right):
                if flat[c:limit:cols].count(b"#") == rows:
                    return -1
    return None


def _bfs(flat, rows, cols, sr, sc, er, ec):
    """One-frontier BFS; the original submitted inner loop."""
    open_cells = flat.translate(_WALL_AND_CLOSED)
    width = cols + 2
    cells = bytearray((rows + 2) * width)
    dst = width + 1
    for r in range(rows):
        cells[dst:dst + cols] = open_cells[r * cols:(r + 1) * cols]
        dst += width
    start = (sr + 1) * width + sc + 1
    end = (er + 1) * width + ec + 1
    cells[start] = 0
    queue = [start]
    append = queue.append
    head = 0
    distance = 0
    while head < len(queue):
        layer_end = len(queue)
        distance += 1
        while head < layer_end:
            pos = queue[head]
            head += 1
            nxt = pos - 1
            if cells[nxt]:
                if nxt == end:
                    return distance
                cells[nxt] = 0
                append(nxt)
            nxt = pos + 1
            if cells[nxt]:
                if nxt == end:
                    return distance
                cells[nxt] = 0
                append(nxt)
            nxt = pos - width
            if cells[nxt]:
                if nxt == end:
                    return distance
                cells[nxt] = 0
                append(nxt)
            nxt = pos + width
            if cells[nxt]:
                if nxt == end:
                    return distance
                cells[nxt] = 0
                append(nxt)
    return -1


def _bidir(flat, rows, cols, sr, sc, er, ec):
    """Alternating-layer bidirectional BFS on two padded byte grids."""
    open_cells = flat.translate(_WALL_AND_CLOSED)
    width = cols + 2
    cf = bytearray((rows + 2) * width)
    dst = width + 1
    for r in range(rows):
        cf[dst:dst + cols] = open_cells[r * cols:(r + 1) * cols]
        dst += width
    cb = cf[:]
    start = (sr + 1) * width + sc + 1
    end = (er + 1) * width + ec + 1
    cf[start] = 0
    cb[end] = 0
    ff = [start]
    bb = [end]
    fd = bd = 0
    while ff and bb:
        fd += 1
        nf = []
        ap = nf.append
        for pos in ff:
            nxt = pos - 1
            if cf[nxt]:
                cf[nxt] = 0
                if not cb[nxt]:
                    return fd + bd
                ap(nxt)
            nxt = pos + 1
            if cf[nxt]:
                cf[nxt] = 0
                if not cb[nxt]:
                    return fd + bd
                ap(nxt)
            nxt = pos - width
            if cf[nxt]:
                cf[nxt] = 0
                if not cb[nxt]:
                    return fd + bd
                ap(nxt)
            nxt = pos + width
            if cf[nxt]:
                cf[nxt] = 0
                if not cb[nxt]:
                    return fd + bd
                ap(nxt)
        ff = nf
        if not ff:
            return -1
        bd += 1
        nb = []
        ap = nb.append
        for pos in bb:
            nxt = pos - 1
            if cb[nxt]:
                cb[nxt] = 0
                if not cf[nxt]:
                    return fd + bd
                ap(nxt)
            nxt = pos + 1
            if cb[nxt]:
                cb[nxt] = 0
                if not cf[nxt]:
                    return fd + bd
                ap(nxt)
            nxt = pos - width
            if cb[nxt]:
                cb[nxt] = 0
                if not cf[nxt]:
                    return fd + bd
                ap(nxt)
            nxt = pos + width
            if cb[nxt]:
                cb[nxt] = 0
                if not cf[nxt]:
                    return fd + bd
                ap(nxt)
        bb = nb
        if not bb:
            return -1
    return -1


def shortest_distance(block):
    if block.endswith(b"\n"):
        rows = block.count(b"\n")
    else:
        rows = block.count(b"\n") + 1
    flat = block.replace(b"\n", b"")
    cols = len(flat) // rows
    start_pos = flat.find(b"S")
    end_pos = flat.find(b"E")
    if start_pos < 0 or end_pos < 0:
        return -1
    if start_pos == end_pos:
        return 0
    sr, sc = divmod(start_pos, cols)
    er, ec = divmod(end_pos, cols)
    walls = flat.count(b"#")
    quick = _shortcuts(flat, rows, cols, sr, sc, er, ec, walls)
    if quick is not None:
        return quick
    if walls * 100 >= len(flat) * 50:
        return _bfs(flat, rows, cols, sr, sc, er, ec)
    return _bidir(flat, rows, cols, sr, sc, er, ec)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    input_name = next(name for name in os.listdir(input_dir) if name.endswith(".in"))
    with open(os.path.join(input_dir, input_name), "rb") as source:
        data = source.read()
    answers = []
    for block in data.split(b"\n\n"):
        if block:
            answers.append(str(shortest_distance(block)))
    output_name = input_name[:-3] + ".out"
    with open(os.path.join(output_dir, output_name), "wb") as target:
        target.write(("\n".join(answers) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
