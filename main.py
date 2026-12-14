import os

def solve(n, adj):
    """Exact minimum vertex cover = n - maximum independent set.
    Maximum clique (Tomita MCQ, greedy-colouring bound) on the complement."""
    full = (1 << n) - 1
    cadj = [full ^ adj[i] ^ (1 << i) for i in range(n)]
    best = [0]
    cand = full
    for v in range(n):
        if cand >> v & 1:
            best[0] += 1
            cand &= ~(adj[v] | (1 << v))

    def expand(depth, P):
        verts = []
        colors = []
        color = 0
        p = P
        while p:
            color += 1
            avail = p
            while avail:
                l = avail & -avail
                v = l.bit_length() - 1
                verts.append(v)
                colors.append(color)
                p &= ~l
                avail &= ~l
                avail &= ~cadj[v]
        for i in range(len(verts) - 1, -1, -1):
            if depth + colors[i] <= best[0]:
                return
            v = verts[i]
            newP = P & cadj[v]
            if newP:
                expand(depth + 1, newP)
            elif depth + 1 > best[0]:
                best[0] = depth + 1
            P &= ~(1 << v)

    expand(0, full)
    return n - best[0]

def main():
    d = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    o = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = [f for f in os.listdir(d) if f.endswith('.in')][0]
    nums = list(map(int, open(os.path.join(d, name), 'rb').read().split()))
    p = 1
    ans = []
    for _ in range(nums[0]):
        n = nums[p]; m = nums[p + 1]; p += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[p]; v = nums[p + 1]; p += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        ans.append(str(solve(n, adj)))
    os.makedirs(o, exist_ok=True)
    open(os.path.join(o, name[:-3] + '.out'), 'w').write('\n'.join(ans) + '\n')

main()
