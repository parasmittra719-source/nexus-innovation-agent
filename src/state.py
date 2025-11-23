from typing import TypedDict, List, Dict, Any

class GraphState(TypedDict):
    problem: str
    abstract_principles: List[str]
    analogies: List[Dict[str, Any]]
    mapped_solutions: List[str]
    final_proposal: str
