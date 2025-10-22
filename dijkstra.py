import heapq
 
n, m = map(int, input().split())
mat = [[] for _ in range(n + 1)]
 
for _ in range(m):
    a, b, w = map(int, input().split())
    mat[a].append((b, w))
    mat[b].append((a, w))
 
dist = [float("inf")] * (n + 1)
dist[1] = 0
parent = [-1] * (n + 1)
heap = [(0, 1)]
 
while heap:
    current_dist, u = heapq.heappop(heap)
    if current_dist > dist[u]:
        continue
    for v, w in mat[u]:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
            parent[v] = u
            heapq.heappush(heap, (dist[v], v))
 
if dist[n] == float("inf"):
    print(-1)
else:
    path = []
    curr = n
    while curr != -1:
        path.append(curr)
        curr = parent[curr]
    print(*path[::-1])
