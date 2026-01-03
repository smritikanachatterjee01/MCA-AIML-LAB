from collections import defaultdict

class Node:
    def __init__(self, item, count, parent):
        self.item, self.count, self.parent = item, count, parent
        self.children, self.link = {}, None

def build_tree(transactions, min_sup):
    freq = defaultdict(int)
    for t in transactions:
        for i in t: freq[i] += 1
    freq = {i:c for i,c in freq.items() if c >= min_sup}
    if not freq: return None, None

    header = {i:[c, None] for i,c in freq.items()}
    root = Node(None, 1, None)
    for t in transactions:
        items = [i for i in sorted(t, key=lambda x: freq.get(x,0), reverse=True) if i in freq]
        cur = root
        for i in items:
            if i not in cur.children:
                cur.children[i] = Node(i, 1, cur)
                if not header[i][1]: header[i][1] = cur.children[i]
                else:
                    n = header[i][1]
                    while n.link: n = n.link
                    n.link = cur.children[i]
            else:
                cur.children[i].count += 1
            cur = cur.children[i]
    return root, header

def find_prefix(base, header):
    cond = {}
    node = header[base][1]
    while node:
        path, p = [], node.parent
        while p and p.item:
            path.append(p.item)
            p = p.parent
        if path: cond[frozenset(path)] = node.count
        node = node.link
    return cond

def mine(header, min_sup, prefix, freq_sets):
    for item, (count, node) in sorted(header.items(), key=lambda x: x[1][0]):
        new_pat = prefix | {item}
        freq_sets[frozenset(new_pat)] = count
        cond = find_prefix(item, header)
        trans = [list(p)*c for p, c in cond.items()]
        flat = [x for t in trans for x in [t]]
        tree, new_header = build_tree(flat, min_sup)
        if new_header: mine(new_header, min_sup, new_pat, freq_sets)

# ----- MAIN -----
data = [
    ['milk','bread','butter'],
    ['bread','coffee','sugar'],
    ['milk','bread','butter','coffee'],
    ['bread','butter'],
    ['milk','bread','coffee']
]
min_sup = 2
root, header = build_tree(data, min_sup)
freq_sets = {}
if header: mine(header, min_sup, set(), freq_sets)

print("Frequent Itemsets:")
for s, c in freq_sets.items():
    print(set(s), ":", c)
