import heapq
import os


def solve_one(lines):
    C = len(lines[0])
    W = C + 2
    wall = b'#' * W
    g = wall + b''.join(b'#' + ln + b'#' for ln in lines) + wall
    s = g.find(b'S')
    e = g.find(b'E')
    R = len(lines)
    cells = R * C
    walls = g.count(b'#') - (2 * W + 2 * R)
    if walls == 0:
        sr, sc = divmod(s, W)
        er, ec = divmod(e, W)
        return abs(sr - er) + abs(sc - ec)
    if cells >= 3000 and walls * 100 <= cells * 45:
        sr, sc = divmod(s, W)
        er, ec = divmod(e, W)
        h0 = abs(sr - er) + abs(sc - ec)
        cap = 15 * h0
        if cap < 8000:
            cap = 8000
        ans = _astar(g, W, s, e, er, ec, h0, cap)
        if ans is not None:
            return ans
    return _bibfs(g, W, s, e)


def _astar(g, W, s, e, er, ec, h0, cap):
    gs = {s: 0}
    heap = [(h0, 0, s, h0)]
    push = heapq.heappush
    pop = heapq.heappop
    get = gs.get
    BIG = 1 << 30
    exp = 0
    while heap:
        f, negg, i, h = pop(heap)
        gcur = -negg
        if i == e:
            return gcur
        if gcur != get(i, -1):
            continue
        exp += 1
        if exp > cap:
            return None
        r, c = divmod(i, W)
        ng = gcur + 1
        nb = i + 1
        if g[nb] != 35 and ng < get(nb, BIG):
            gs[nb] = ng
            nh = h + (1 if c >= ec else -1)
            push(heap, (ng + nh, -ng, nb, nh))
        nb = i - 1
        if g[nb] != 35 and ng < get(nb, BIG):
            gs[nb] = ng
            nh = h + (1 if c <= ec else -1)
            push(heap, (ng + nh, -ng, nb, nh))
        nb = i + W
        if g[nb] != 35 and ng < get(nb, BIG):
            gs[nb] = ng
            nh = h + (1 if r >= er else -1)
            push(heap, (ng + nh, -ng, nb, nh))
        nb = i - W
        if g[nb] != 35 and ng < get(nb, BIG):
            gs[nb] = ng
            nh = h + (1 if r <= er else -1)
            push(heap, (ng + nh, -ng, nb, nh))
    return -1


def _bibfs(g, W, s, e):
    dist = [0] * len(g)
    dist[s] = 1
    dist[e] = -1
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    Wm = -W
    while fa and fb:
        if len(fa) <= len(fb):
            na = []
            nd = da + 1
            sv = nd + 1
            ap = na.append
            for i in fa:
                nb = i - 1
                v = dist[nb]
                if v == 0:
                    if g[nb] != 35:
                        dist[nb] = sv
                        ap(nb)
                elif v < 0:
                    return nd - v - 1
                nb = i + 1
                v = dist[nb]
                if v == 0:
                    if g[nb] != 35:
                        dist[nb] = sv
                        ap(nb)
                elif v < 0:
                    return nd - v - 1
                nb = i + Wm
                v = dist[nb]
                if v == 0:
                    if g[nb] != 35:
                        dist[nb] = sv
                        ap(nb)
                elif v < 0:
                    return nd - v - 1
                nb = i + W
                v = dist[nb]
                if v == 0:
                    if g[nb] != 35:
                        dist[nb] = sv
                        ap(nb)
                elif v < 0:
                    return nd - v - 1
            fa = na
            da = nd
        else:
            na = []
            nd = db + 1
            sv = -(nd + 1)
            ap = na.append
            for i in fb:
                nb = i - 1
                v = dist[nb]
                if v == 0:
                    if g[nb] != 35:
                        dist[nb] = sv
                        ap(nb)
                elif v > 0:
                    return nd + v - 1
                nb = i + 1
                v = dist[nb]
                if v == 0:
                    if g[nb] != 35:
                        dist[nb] = sv
                        ap(nb)
                elif v > 0:
                    return nd + v - 1
                nb = i + Wm
                v = dist[nb]
                if v == 0:
                    if g[nb] != 35:
                        dist[nb] = sv
                        ap(nb)
                elif v > 0:
                    return nd + v - 1
                nb = i + W
                v = dist[nb]
                if v == 0:
                    if g[nb] != 35:
                        dist[nb] = sv
                        ap(nb)
                elif v > 0:
                    return nd + v - 1
            fb = na
            db = nd
    return -1


def main():
    indir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    names = os.listdir(indir)
    name = names[0]
    with open(indir + '/' + name, 'rb') as fh:
        data = fh.read()
    out = []
    for chunk in data.split(b'\n\n'):
        lines = chunk.split(b'\n')
        while lines and not lines[-1]:
            lines.pop()
        if not lines:
            continue
        out.append(str(solve_one(lines)))
    outname = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open(outdir + '/' + outname, 'w') as fh:
        fh.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
