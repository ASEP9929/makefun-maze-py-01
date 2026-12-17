import os

# Translate table: '#' (35) and '\n' (10) become 1 (wall), every other
# byte becomes 0 (open).  S and E therefore start out open and are
# marked by hand below.
_TABLE = bytes([0] * 10 + [1] + [0] * 24 + [1] + [0] * 220)


def solve(chunk):
    """Shortest 4-direction path length from S to E in one maze, or -1.

    chunk holds the maze rows joined by single newlines, with no
    trailing newline.
    """
    nl = chunk.find(b"\n")
    cols = len(chunk) if nl < 0 else nl
    stride = cols + 1
    si = chunk.find(b"S")
    ei = chunk.find(b"E")
    if b"#" not in chunk:
        # No walls at all: the answer is the row-plus-column distance.
        return abs(si // stride - ei // stride) + abs(
            si % stride - ei % stride
        )

    # The grid is padded with a wall row above and below, and the
    # newline at the end of each row is itself a wall, so a step of
    # +-1 or +-stride can never leave the grid or wrap around.  A list
    # of small ints is used for the marks: it indexes faster than a
    # bytearray, which matters more than the extra memory.
    g = list(
        bytearray(b"\n" * stride + chunk + b"\n" + b"\n" * stride).translate(
            _TABLE
        )
    )
    start = stride + si
    goal = stride + ei
    g[start] = 2
    g[goal] = 3

    # Bidirectional breadth-first search, one whole level at a time.
    # Cells reached from S are marked 2, cells reached from E are
    # marked 3.  total is (radius of the S ball) + (radius of the E
    # ball) + 1.  While the two balls are disjoint the answer is at
    # least total, so the first step from one ball into the other
    # proves the answer is exactly total, with no need to finish the
    # level or to store per-cell distances.
    #
    # The smaller frontier is expanded, but with a bias towards the S
    # side: E's frontier must be less than half of S's before E is
    # expanded.  With no path, the S side then runs out first without
    # the E side having explored its whole region too, while on open
    # grids the two balls still meet near the middle.
    front_a = [start]
    front_b = [goal]
    total = 1
    w = stride
    while front_a and front_b:
        if len(front_a) <= len(front_b) + len(front_b):
            nxt = []
            append = nxt.append
            for p in front_a:
                q = p - 1
                v = g[q]
                if not v:
                    g[q] = 2
                    append(q)
                elif v == 3:
                    return total
                q = p + 1
                v = g[q]
                if not v:
                    g[q] = 2
                    append(q)
                elif v == 3:
                    return total
                q = p - w
                v = g[q]
                if not v:
                    g[q] = 2
                    append(q)
                elif v == 3:
                    return total
                q = p + w
                v = g[q]
                if not v:
                    g[q] = 2
                    append(q)
                elif v == 3:
                    return total
            front_a = nxt
        else:
            nxt = []
            append = nxt.append
            for p in front_b:
                q = p - 1
                v = g[q]
                if not v:
                    g[q] = 3
                    append(q)
                elif v == 2:
                    return total
                q = p + 1
                v = g[q]
                if not v:
                    g[q] = 3
                    append(q)
                elif v == 2:
                    return total
                q = p - w
                v = g[q]
                if not v:
                    g[q] = 3
                    append(q)
                elif v == 2:
                    return total
                q = p + w
                v = g[q]
                if not v:
                    g[q] = 3
                    append(q)
                elif v == 2:
                    return total
            front_b = nxt
        total += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = []
    for chunk in data.split(b"\n\n"):
        if chunk.endswith(b"\n"):
            chunk = chunk[:-1]
        answers.append(str(solve(chunk)))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(("\n".join(answers) + "\n").encode())


main()
