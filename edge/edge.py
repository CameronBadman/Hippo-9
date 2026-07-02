from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Edge:
    summary_vec: tuple[float, ...]
    full_vec: tuple[float, ...]
