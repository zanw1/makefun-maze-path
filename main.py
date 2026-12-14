import os


def solve(raw, rows, cols):
    width = cols + 1
    start = raw.find(83)
    goal = raw.find(69)
    if raw.count(35) == 0:
        sr, sc = divmod(start, width)
        gr, gc = divmod(goal, width)
        return abs(sr - gr) + abs(sc - gc)
    for pos in (start, goal):
        r, c = divmod(pos, width)
        if ((c == 0 or raw[pos - 1] == 35)
                and (c == cols - 1 or raw[pos + 1] == 35)
                and (r == 0 or raw[pos - width] == 35)
                and (r == rows - 1 or raw[pos + width] == 35)):
            return -1
    if rows * cols >= 4096:
        # Bit-parallel level expansion: one big int holds the whole
        # grid, the newline at each row end doubles as a wall column,
        # so plain shifts never wrap into the next row. A narrow
        # frontier after 64 levels means a corridor maze whose level
        # count would explode; those go to the flat cell search below.
        table = bytes(48 if b in (35, 10) else 49 for b in range(256))
        free = int(raw.translate(table), 2)
        total = rows * width
        frontier = 1 << (total - 1 - start)
        target = 1 << (total - 1 - goal)
        free &= ~frontier
        dist = 0
        while frontier and dist < 4000:
            spread = frontier | (frontier << (width + 1))
            frontier = ((spread >> 1) | (spread >> width)) & free
            dist += 1
            if frontier & target:
                return dist
            if dist == 64 and frontier.bit_count() < 6:
                break
            free &= ~frontier
        else:
            if not frontier:
                return -1
    # Flat padded grid, visited cells overwritten with '#'. The pad
    # rows and the newline column keep every neighbour index inside
    # the array, so the inner loop needs no bounds checks. Open
    # bytes ('.', 'S', 'E') are all above '#', walls and LF below.
    grid = bytearray(b"#" * width + raw + b"#" * width)
    start += width
    goal += width
    grid[start] = 35
    queue = [start]
    append = queue.append
    dist = 0
    head = 0
    while head < len(queue):
        dist += 1
        level_end = len(queue)
        while head < level_end:
            pos = queue[head]
            head += 1
            nxt = pos - 1
            if grid[nxt] > 35:
                if nxt == goal:
                    return dist
                grid[nxt] = 35
                append(nxt)
            nxt = pos + 1
            if grid[nxt] > 35:
                if nxt == goal:
                    return dist
                grid[nxt] = 35
                append(nxt)
            nxt = pos - width
            if grid[nxt] > 35:
                if nxt == goal:
                    return dist
                grid[nxt] = 35
                append(nxt)
            nxt = pos + width
            if grid[nxt] > 35:
                if nxt == goal:
                    return dist
                grid[nxt] = 35
                append(nxt)
    return -1


indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = [n for n in os.listdir(indir) if n.endswith(".in")][0]
with open(indir + "/" + name, "rb") as fh:
    data = fh.read()
nl = data.index(10)
head = data[:nl].split()
answer = solve(data[nl + 1:], int(head[0]), int(head[1]))
with open(outdir + "/" + name[:-3] + ".out", "wb") as fh:
    fh.write(str(answer).encode() + b"\n")
