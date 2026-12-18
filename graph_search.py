"""BFS and DFS implementations on an adjacency-list graph."""
from collections import deque


class Graph:
    def __init__(self, directed=False):
        self.adj = {}
        self.directed = directed

    def add_edge(self, u, v):
        self.adj.setdefault(u, [])
        self.adj.setdefault(v, [])
        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)

    # ---------- BFS (queue, level by level) ----------
    def bfs(self, start):
        visited = {start}
        queue = deque([start])
        order = []
        while queue:
            node = queue.popleft()
            order.append(node)
            for nb in self.adj[node]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append(nb)
        return order

    # ---------- DFS, recursive (call stack) ----------
    def dfs_recursive(self, start, visited=None, order=None):
        if visited is None:
            visited, order = set(), []
        visited.add(start)
        order.append(start)
        for nb in self.adj[start]:
            if nb not in visited:
                self.dfs_recursive(nb, visited, order)
        return order

    # ---------- DFS, iterative (explicit stack) ----------
    def dfs_iterative(self, start):
        visited, order = set(), []
        stack = [start]
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            order.append(node)
            # reversed() so neighbours are visited in listed order
            for nb in reversed(self.adj[node]):
                if nb not in visited:
                    stack.append(nb)
        return order

    # ---------- BFS shortest path (unweighted) ----------
    def shortest_path(self, start, goal):
        parent = {start: None}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            if node == goal:
                path = []
                while node is not None:
                    path.append(node)
                    node = parent[node]
                return path[::-1]
            for nb in self.adj[node]:
                if nb not in parent:
                    parent[nb] = node
                    queue.append(nb)
        return None


if __name__ == "__main__":
    g = Graph()
    for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"),
                 ("C", "F"), ("E", "F")]:
        g.add_edge(u, v)

    print("BFS from A            :", g.bfs("A"))
    print("DFS (recursive) from A:", g.dfs_recursive("A"))
    print("DFS (iterative) from A:", g.dfs_iterative("A"))
    print("Shortest path A -> F  :", g.shortest_path("A", "F"))