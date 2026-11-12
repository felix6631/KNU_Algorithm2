"""
당신은 철도망을 이용해 한 도시에서 다른 도시까지 여행을 하고 싶다. 철도망은 여러 개의
역들과 그들을 잇는 노선으로 구성되어 있다. 각 구간별로 철도의 운행 속도가 정해져 있다.

당신은 멀미를 심하게 하는 편이라, 철도가 가속과 감속을 반복하면 매우 괴롭다. 따라서,
가능한한 여행 중에는 항상 비슷한 속도로 여행하고 싶어한다. 철도망이 주어질 때, 여행
구간 중 최대 운행 속도와 최소 운행 속도의 차를 최소화하는 경로를 찾는 프로그램을 작
성하라.

입력
입력의 첫 줄에는 테스트 케이스의 수 C (<= 50) 가 주어진다. 각 테스트 케이스의 첫 줄에
는 철도역의 수 N (<= 2000) 과 운행 구간의 수 M (<= 4000) 이 주어진다. 각 철도역은
0 부터 N-1 까지의 정수로 주어진다. 그 후 M줄에 각 3개의 정수로 운행 구간의 정보가 주
어진다. 구간의 정보는 a b c 로 표현되며, 이때 이 구간은 a번 철도역과 b번 철도역 사이를
운행하며 속도는 c 이다. 모든 구간은 양방향 통행이 가능하다. 속도는 1000 이하의 음이
아닌 정수이다.
입력
출력
시작 철도역은 항상 0번이고, 도착할 철도역은 항상 N-1번이다.

출력
각 테스트 케이스마다 속도 차이의 최소값을 출력한다

예제 입력
3
2 1
0 1 100
4 3
0 1 127
1 2 14
2 3 96
4 4
0 1 100
1 3 99
0 2 17
2 3 10

예제 출력
0
113
1
"""
import sys
input = sys.stdin.readline

INF = float('inf')

def find(a):
    # if its parent is itself, iff it is the root of the set, return it
    if a == parent[a]:
        return a

    # Today's key point: path compression
    """ 
    This function compresses the path from node 'a' 
    to its root by making each node point directly to the root.

    amortized analysis:
    The time complexity of the find operation with path compression is O(α(n)), 
    where α(n) is the inverse Ackermann function, which grows very slowly.

    What is Ackermann function?
    The Ackermann function is a recursive mathematical function that grows very
    quickly.

    """
    parent[a] = find(parent[a])  # path compression
    return parent[a]

def union(a, b):
    p, q = find(a), find(b)
    if p != q:
        # Today's another topic: union by rank
        """
        This function merges two disjoint sets by linking
        the root of one set to the root of the other.
        In this implementation, we simply link the root of one set 
        to the root of the other without considering the rank or size of the trees. 
        This can lead to unbalanced trees, which may result in longer paths 
        and slower find operations in the future.
        """
        if rank[p] > rank[q]:
            p, q = q, p # swap p and q
        parent[p] = q
        if rank[p] == rank[q]:
            rank[q] += 1

def dfs(here, lo, hi):
    if here == n - 1:
        return True
    else:
        visited[here] = True
        for there, weight in adj[here].items():
            if not visited[there] and lo <= weight <= hi:
                if dfs(there, lo, hi):
                    return True
        return False

def has_path(lo, hi):
    global visited
    visited = [False] * n
    return dfs(0, lo, hi)

def min_upperbound_kruskal(low):
    global parent, rank
    parent = list(range(n))
    rank = [1] * n

    for i in range(m):
        u, v, w = edges[i]
        if w >= weights[low]:
            union(u, v)
            if find(0) == find(n - 1):
                return w
    return INF

def min_diff():
    ret = INF
    for i in range(len(weights)):
        min_upper = min_upperbound_kruskal(i)
        ret = min(ret, min_upper - weights[i])
    return ret

def tpath():
    global weights
    edges.sort(key = lambda x: x[2])
    weights = {edges[i][2] for i in range(m)}
    weights = sorted(list(weights))
    ret = INF
    for i in range(len(weights)):
        min_upperbound = min_upperbound_kruskal(i)
        ret = min(ret, min_upperbound - weights[i])
    return ret


for _ in range(int(input())):
    n, m = map(int, input().split())
    edges = [list(map(int, input().split())) for _ in range(m)]
    ret = tpath()
    print(0 if ret == INF else ret)
