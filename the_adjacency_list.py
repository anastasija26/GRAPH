# Функция создания списка смежности из списка рёбер
def edges_to_adj_list(edges):
    """Преобразует список рёбер в список смежности ориентированного графа."""
    adj_list = {}
    for u, v in edges:
        if u not in adj_list:
            adj_list[u] = []
        if v not in adj_list:
            adj_list[v] = []
        adj_list[u].append(v)
    return adj_list

# Пример использования
edges = [("A", "B"), ("B", "C"), ("C", "A"), ("A", "C")]
graph = edges_to_adj_list(edges)
print("Список смежности:")
print(graph)

# Функции для добавления вершины и ребра
class GraphAdjList:
    def __init__(self, edges=None):
        """Граф на основе списка смежности."""
        self.adj_list = {}
        if edges:
            for u, v in edges:
                self.add_edge(u, v)
    
    def add_vertex(self, vertex):
        """Добавить вершину в граф (если её ещё нет)."""
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []
    
    def add_edge(self, from_vertex, to_vertex):
        """
        Добавить ориентированное ребро from_vertex -> to_vertex.
        Если вершина ещё не существует, добавляется автоматически.
        """
        for v in [from_vertex, to_vertex]:
            if v not in self.adj_list:
                self.add_vertex(v)
        if to_vertex not in self.adj_list[from_vertex]:
            self.adj_list[from_vertex].append(to_vertex)
    
    def __str__(self):
        lines = []
        for v, neighbors in self.adj_list.items():
            lines.append(f"{v} -> {neighbors}")
        return "\n".join(lines)

# Пример тестирования
if __name__ == "__main__":
    edges = [("A", "B"), ("B", "C")]
    g = GraphAdjList(edges)
    g.add_edge("C", "A")
    g.add_edge("A", "C")
    g.add_vertex("D")          # добавили изолированную вершину
    g.add_edge("C", "D")       # добавили ребро C -> D
    
    print("\nГраф (список смежности):")
    print(g)