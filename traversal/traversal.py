import heapq
from dataclasses import dataclass
from typing import Protocol

from edge import Edge
from graph import Graph
from node import Node, NodeId


@dataclass(frozen=True, slots=True)
class Candidate:
    src: NodeId
    dst: NodeId
    src_node: Node
    dst_node: Node
    edge: Edge


@dataclass(frozen=True, slots=True)
class TraversalStep:
    src: NodeId
    dst: NodeId
    score: float
    edge: Edge
