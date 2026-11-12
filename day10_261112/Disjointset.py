n = 8
parent = [i for i in range(n)]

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
        if reank[p] == rank[q]:
            rank[q] += 1

def kruskal(edges):
    global parent, rank
    parent = list(range(n))
    rank = [1] * n
    selected = []
    ret = 0

    for i in range(m):
        u, v, w = edges[i]
        if find(u) != find(v):
            union(u, v)
            selected.append((u, v))
            ret += w
        if len(selected) == n - 1:
            break
    return ret, selected



print(parent)
for i, j in [(0, 2), (1, 2), (3, 4), (6, 4), (7, 4), (4, 5)]:
    union(i, j)
    print(parent)

union(1, 4)
print(parent)