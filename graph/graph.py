from edge import Edge
from node import Node, NodeId


class Graph:
    def __init__(self) -> None:
        self.nodes: dict[NodeId, Node] = {}
        self.connections: dict[NodeId, dict[NodeId, Edge]] = {}

    def add_node(self, node: Node) -> None:
        if node.id in self.nodes:
            raise ValueError(f"node already exists: {node.id}")

        self.nodes[node.id] = node
        self.connections.setdefault(node.id, {})

    def add_edge(self, src: NodeId, dst: NodeId, edge: Edge) -> None:
        if src not in self.nodes:
            raise KeyError(f"missing source node: {src}")

        if dst not in self.nodes:
            raise KeyError(f"missing destination node: {dst}")

        self.connections[src][dst] = edge

    def get_node(self, node_id: NodeId) -> Node:
        return self.nodes[node_id]

    def edges_from(self, src: NodeId) -> dict[NodeId, Edge]:
        return self.connections.get(src, {})
