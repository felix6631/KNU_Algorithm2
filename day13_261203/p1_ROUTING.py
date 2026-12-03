import sys 
input = sys.stdin.readline 
from heapq import *
n = 0
graph = {}
INF = float('inf')

def dijkstra(src):
    global n, graph 
    dist = [INF] * n
    dist[src] = 1
    pq = [(dist[src],src)]
    while pq:
        cost, here = heappop(pq)
        if dist[here] < cost: continue 
        for there, weight in graph[here]:
            nextdist = cost * weight 
            if dist[there] > nextdist: 
                dist[there] = nextdist 
                heappush(pq,(nextdist, there))
    return dist


for _ in range(int(input())):
    n, m = map(int, input().split())
    graph = {i:{} for i in range(n)}
    for _ in range(m):
        a, b, c = input().split()
        a, b, c = int(a), int(b), float(c)
        graph[a][b] = c
        graph[b][a] = c
    dist = dijkstra(0) 
    print(dist[n-1])