from _heapq import heappush, heappop, heapify
from os import listdir, environ

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    out = []
    p = 1
    for _ in range(nums[0]):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3
        adj = [[] for _ in range(n)]
        dist = [INF] * n
        heap = []
        for h in nums[p:p + s]:
            dist[h] = 0
            heap.append(h)
        heapify(heap)
        p += s
        end = p + 3 * m
        it = iter(nums[p:end])
        for u, v, w in zip(it, it, it):
            adj[u].append((v, w))
        p = end
        push = heappush
        pop = heappop
        total = 0
        reached = 0
        while heap:
            x = pop(heap)
            d = x >> 13
            u = x & 8191
            if d != dist[u]:
                continue
            reached += 1
            total += d
            if reached == n:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{reached} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in listdir(in_dir):
        if name.endswith(".in"):
            with open(in_dir + "/" + name, "rb") as f:
                data = f.read()
            with open(out_dir + "/" + name[:-3] + ".out", "w") as f:
                f.write(solve(data))


main()
