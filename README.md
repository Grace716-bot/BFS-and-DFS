# BFS-and-DFS
algorithm and program to implement BFS and DFS


##S (i) Algorithm to learn BFS (Breadth-First Search)
Idea: explore level by level, using a **queue** (FIFO).

```
BFS(graph, start):
    create empty queue Q and empty set visited
    add start to visited; enqueue start into Q
    while Q is not empty:
        node = dequeue(Q)
        process(node)
        for each neighbour of node:
            if neighbour not in visited:
                add neighbour to visited
                enqueue neighbour into Q
```

## (i) Algorithm to learn DFS (Depth-First Search)
Idea: go as deep as possible, then backtrack, using a **stack** (LIFO) or recursion.

```
DFS(graph, node, visited):
    add node to visited
    process(node)
    for each neighbour of node:
        if neighbour not in visited:
            DFS(graph, neighbour, visited)
```

## (ii) Program
See `graph_search.py`, which implements BFS and DFS.
