"""
Segment Tree implementation in Python.

Segment trees are a data structure that allows for efficient range queries and updates on an array. 
They are particularly useful for problems involving intervals, such as finding the sum, minimum, or maximum of elements in a given range.
By using a segment tree, we can perform these operations in O(log n) time complexity,
making it much faster than a naive approach that would take O(n) time.

Basic Ideas:
1. Root represends the whole array.
2. Left child represents the left half of the array, right child vice versa.
2-1. What child node represents is different depending on the operation we want to perform (sum, min, max, etc.).
3. Leaf nodes represent individual elements of the array.

Question from 2-1:
- What if we want to perform multiple operations (e.g., sum and min) on the same segment tree?
Answer:
- We can create a segment tree that stores multiple values at each node, allowing us to perform
different operations on the same segment tree.
For example, we can store both the sum and the minimum value of a range in each node, 
allowing us to perform both operations efficiently.

Representation on array:
- The segment tree can be represented as an array where each index corresponds to a node in the tree.
- The root node is at index 0.
- For any node at index i:
  - Its left child is at index 2 * i + 1.
  - Its right child is at index 2 * i + 2.
- The leaf nodes are stored in the second half of the array.
- 4*n is enough for the size of the segment tree array, where n is the size of the input array.
We can proof that 4*n >= 2 * 2^ceil(log2(n)) - 1, which is the maximum number of nodes in a segment tree for an array of size n.
"""

def init(node:int, low:int, high:int) -> int:
    """
    Initializes the segment tree by recursively building it from the input array.

    Args:
        node (int): The current node index in the segment tree.
        low (int): The starting index of the range represented by this node.
        high (int): The ending index of the range represented by this node.

    Returns:
        int: The value stored at this node (e.g., minimum value in the range).
    """
    if low == high:
        range_min[node] = arr[low]
        return range_min[node]
    
    mid = (low + high) // 2
    left_min = init(2 * node, low, mid)
    right_min = init(2 * node + 1, mid + 1, high)
    range_min[node] = min(left_min, right_min)
    return range_min[node]

def query(node:int, low:int, high:int, qlow:int, qhigh:int) -> int:
    """
    Queries the segment tree to find the minimum value in a given range.

    Args:
        node (int): The current node index in the segment tree.
        low (int): The starting index of the range represented by this node.
        high (int): The ending index of the range represented by this node.
        qlow (int): The starting index of the query range.
        qhigh (int): The ending index of the query range.

    Returns:
        int: The minimum value in the specified query range.
    """
    if qlow <= low and high <= qhigh:
        return range_min[node]
    
    if high < qlow or low > qhigh:
        return float('inf')
    
    mid = (low + high) // 2
    left_min = query(2 * node, low, mid, qlow, qhigh)
    right_min = query(2 * node + 1, mid + 1, high, qlow, qhigh)
    return min(left_min, right_min)

def update(node:int, low:int, high:int, idx:int, value:int) -> None:
    """
    Updates the segment tree when an element in the input array is modified.

    Args:
        node (int): The current node index in the segment tree.
        low (int): The starting index of the range represented by this node.
        high (int): The ending index of the range represented by this node.
        idx (int): The index of the element to be updated in the input array.
        value (int): The new value to be assigned to the element at index idx.
    """
    if idx < low or high < idx:
        return range_min[node]

    elif low == high:
        range_min[node] = value
        return range_min[node]
    else :
        mid = (low + high) // 2
        left_min = update(2 * node, low, mid, idx, value)
        right_min = update(2 * node + 1, mid + 1, high, idx, value)
        range_min[node] = min(left_min, right_min)
        return range_min[node]
arr = [75, 30, 99, 38, 50, 51, 52, 20, 81]
n = len(arr)
"""
We be able to use length like "2*n if n & (n - 1) == 0 else (1 << (n.bit_length() + 1))" but...
we could just use 4*n for simplicity.
"""
range_min = [0] * (4*n)
init(1, 0, n-1)