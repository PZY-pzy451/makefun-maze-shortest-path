"""Shortest-path solver for the make.fun Maze bounty.

Reads the single input file from MAKEFUN_INPUT_DIR (or /input) and writes
one shortest-path distance per maze to MAKEFUN_OUTPUT_DIR (or /output).
The search is an iterative BFS over a wall-padded byte grid.
"""

import os

_WALL_AND_CLOSED = bytes(0 if i == 35 else 1 for i in range(256))


def shortest_distance(block):
    """Return the fewest moves from S to E in one maze block, or -1."""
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

    # With no walls every cell is open, so the grid distance is Manhattan.
    if 35 not in flat:
        return abs(sr - er) + abs(sc - ec)

    # 0 means wall, closed, or already visited. 1 means open and unseen.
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


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    input_name = next(
        name for name in os.listdir(input_dir) if name.endswith(".in")
    )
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
