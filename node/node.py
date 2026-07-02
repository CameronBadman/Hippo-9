from dataclasses import dataclass

NodeId = int


@dataclass(frozen=True, slots=True)
class Node:
    id: int
    summary_vec: tuple[float, ...]
    full_vec: tuple[float, ...]
