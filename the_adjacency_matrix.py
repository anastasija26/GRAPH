# Создание матрицы смежности из списка рёбер
def edges_to_adj_matrix(edges, n_vertices):
    """Преобразует список рёбер в матрицу смежности ориентированного графа."""
    # инициализируем матрицу нулями
    adj_matrix = [[0] * n_vertices for _ in range(n_vertices)]
    # заполняем матрицу по рёбрам
    for u, v in edges:
        if 0 <= u < n_vertices and 0 <= v < n_vertices:
            adj_matrix[u][v] = 1
    return adj_matrix


# Пример использования
edges = [(0, 1), (1, 2), (2, 0), (0, 2)]
matrix = edges_to_adj_matrix(edges, 3)
print("Матрица смежности графа (вершины 0, 1, 2):")
for i, row in enumerate(matrix):
    print(f"из вершины {i}: {row}")


# Функции для добавления вершины и ребра
class GraphAdjMatrix:
    def __init__(self, vertices=None, edges=None):
        """Граф на основе матрицы смежности."""
        self.vertices = vertices[:] if vertices else []
        self.vertex_to_index = {v: i for i, v in enumerate(self.vertices)}
        n = len(self.vertices)
        self.adj_matrix = [[0] * n for _ in range(n)]

        # добавляем рёбра
        if edges:
            for u, v in edges:
                self.add_edge(u, v)

    def add_vertex(self, vertex):
        """Добавить вершину в граф."""
        if vertex in self.vertex_to_index:
            return  # вершина уже есть
        idx = len(self.vertices)
        self.vertices.append(vertex)
        self.vertex_to_index[vertex] = idx

        # увеличиваем матрицу на одну строку и столбец
        for row in self.adj_matrix:
            row.append(0)
        self.adj_matrix.append([0] * len(self.vertices))

    def add_edge(self, from_vertex, to_vertex):
        """
        Добавить ориентированное ребро from_vertex -> to_vertex.
        Если вершина ещё не в графе, добавляется автоматически.
        """
        for v in [from_vertex, to_vertex]:
            if v not in self.vertex_to_index:
                self.add_vertex(v)
        i = self.vertex_to_index[from_vertex]
        j = self.vertex_to_index[to_vertex]
        self.adj_matrix[i][j] = 1

    def print_matrix(self):
        """Вывести матрицу смежности и список вершин."""
        print("\nДобавление вершины и ребра:")
        print("Вершины:", self.vertices)
        print("Матрица смежности:")
        for row in self.adj_matrix:
            print(row)


# Пример тестирования
if __name__ == "__main__":
    # создаём граф с начальными вершинами и рёбрами
    g = GraphAdjMatrix(
        vertices=["A", "B", "C"],
        edges=[("A", "B"), ("B", "C")]
    )
    g.add_edge("C", "A")
    g.add_edge("A", "C")  # добавим ещё одно ребро
    g.add_vertex("D")      # добавим новую вершину
    g.add_edge("C", "D")   # и ребро из C в D

    g.print_matrix()