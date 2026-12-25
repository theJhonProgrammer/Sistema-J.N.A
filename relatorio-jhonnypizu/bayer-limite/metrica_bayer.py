import math
def bayer_rank(x, y, k):
    v = 0
    for b in range(k):
        r = (y >> b) & 1; c = (x >> b) & 1
        d = ((r ^ c) << 1) | r
        v |= d << (2 * (k - 1 - b))
    return v
def metrica(k):
    size = 1 << k; total = size * size; pts = [None] * total
    for y in range(size):
        for x in range(size):
            pts[bayer_rank(x, y, k)] = (x, y)
    grid = set(); best = None; soma = 0.0; cont = 0
    for m in range(1, total + 1):
        x, y = pts[m - 1]
        if m == 1:
            grid.add((x, y)); continue
        if best is None:
            x0, y0 = next(iter(grid)); best = math.hypot(x - x0, y - y0)
        else:
            r = int(math.ceil(best))
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    if (x + dx, y + dy) in grid:
                        d = math.hypot(dx, dy)
                        if d < best: best = d
        grid.add((x, y)); soma += best; cont += 1
    return soma / cont
if __name__ == '__main__':
    import sys
    for k in range(2, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 6):
        print(k, f"{metrica(k):.10f}")
