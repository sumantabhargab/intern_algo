from collections import deque

def bfs(graph, start, goal):
    """
    Performs Breadth-First Search (BFS) to find the shortest path
    in an unweighted graph.

    Parameters:
        graph (dict): Adjacency list representation of the graph.
        start: Starting node.
        goal: Destination node.

    Returns:
        path (list): Shortest path from start to goal.
    """

    queue = deque([[start]])   # Queue stores paths
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbour in graph[node]:
                new_path = list(path)
                new_path.append(neighbour)
                queue.append(new_path)

    return None


# ---------------- Example Graph ---------------- #

graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1, 5],
    5: [2, 4]
}

start = 0
goal = 5

path = bfs(graph, start, goal)

print("Shortest Path:", path)
print("Number of Edges:", len(path) - 1)