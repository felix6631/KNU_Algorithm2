class TrieNode:
    def __init__(self):
        self.children = {}
        self.terminal = False

    def insert(self, string):
        if not string:
            self.terminal = True
        else:
            char = string[0]
            if char not in self.children:
                self.children[char] = TrieNode()
            self.children[char].insert(string[1:])

    def find(self, string):
        if not string:
            return self
        else:
            char = string[0]
            if char not in self.children:
                return None
            return self.children[char].find(string[1:])

S = ["BE", "BET", "BUS", "TEA", "TEN"]
root = TrieNode()
for s in S:
    root.insert(s)
for s in S + ["BUT", "TE"]:
    node = root.find(s)
    if node:
        if node.terminal:
            print(f"{s} is in the trie.")
        else:
            print(f"{s} is a prefix in the trie but not a complete word.")
    else:
        print(f"{s} is NOT in the trie.")