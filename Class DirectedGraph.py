class DirectedGraph:
    """Реализует ориентированный граф."""

    def __init__(self):
        """Инициализирует пустой ориентированный граф."""
        self.graph = {}

    def add_vertex(self, vertex):
        """Добавить вершину в граф, если её ещё нет."""
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, from_vertex, to_vertex):
        """Добавить ориентированное ребро."""
        # автоматически добавляем вершины, если нужно
        if from_vertex not in self.graph:
            self.add_vertex(from_vertex)
        if to_vertex not in self.graph:
            self.add_vertex(to_vertex)
        # избегаем дубликатов рёбер
        if to_vertex not in self.graph[from_vertex]:
            self.graph[from_vertex].append(to_vertex)

    def __str__(self):
        """Возвращает строковое представление графа."""
        lines = []
        for v, neighbors in self.graph.items():
            lines.append(f"{v} -> {neighbors}")
        return "\n".join(lines)


# Тестирование реализации
if __name__ == "__main__":
    g = DirectedGraph()

    # добавляем вершины
    g.add_vertex("A")
    g.add_vertex("B")
    g.add_vertex("C")
    g.add_vertex("D")

    # добавляем ориентированные рёбра
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "D")
    g.add_edge("D", "A")

    print("Ориентированный граф:")
    print(g)