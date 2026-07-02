from edge import Edge
from graph import Graph
from node import Node


def main() -> None:
    graph = Graph()

    a = Node(
        id=1,
        summary_vec=(0.1, 0.2),
        full_vec=(0.1, 0.2, 0.3),
    )

    b = Node(
        id=2,
        summary_vec=(0.8, 0.4),
        full_vec=(0.8, 0.4, 0.6),
    )

    edge = Edge(
        summary_vec=(0.9, 0.1),
        full_vec=(0.9, 0.1, 0.5),
    )

    graph.add_node(a)
    graph.add_node(b)
    graph.add_edge(1, 2, edge)

    print(graph.get_node(1))
    print(graph.get_edge(1, 2))
    print(graph.neighbours(1))


if __name__ == "__main__":
    main()
