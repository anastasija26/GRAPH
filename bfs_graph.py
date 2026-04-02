from collections import deque


def bfs(graph, start):
    """Обход ориентированного графа в ширину (BFS) из вершины start."""
    visited = set()           # посещённые вершины
    queue = deque([start])    # очередь для BFS
    order = []                # порядок обхода
    visited.add(start)

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        # все рёбра из вершины vertex
        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


# Пример использования (с графом из предыдущего задания)
if __name__ == "__main__":
    # представление графа в виде словаря смежности
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D"],
        "D": ["A"],
    }

    result = bfs(graph, "A")
    print("BFS обход (порядок посещения):", result)