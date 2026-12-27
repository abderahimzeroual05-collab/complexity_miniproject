from moduleA.moduleA import *

def interval_scheduling(slots):
    slots = mergesort(slots,1)
    res = []
    i = 0
    while i<len(slots):
        if not res or slots[i][0] >= res[-1][1]:
            res.append(slots[i])
        i +=1

    return res

def kruscal(vertices,edges):

    edges = mergesort(edges,2)

    parent = {}
    for v in vertices:
        parent[v]  = v

    def find(v):
        if parent[v] != v:
            return find(parent[v])
        return v

    def union(x,y):
            parent[find(y)] = find(x)


    tree = []
    i = 0
    while i< len(edges) and len(tree) < len(vertices)-1:
        if find(edges[i][0]) != find(edges[i][1]):
            union(edges[i][0],edges[i][1])
            tree.append(edges[i])
        i +=1

    if len(tree) == len(vertices)-1:
        return True,tree
    return False,tree

def prim(vertices,edges):
    
