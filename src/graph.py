from langgraph.graph import StateGraph, START, END
from src.state import GraphState
from src.agents.deconstructor import deconstructor_node
from src.agents.explorer import explorer_node
from src.agents.mapper import mapper_node
from src.agents.innovator import innovator_node

def create_graph():
    workflow = StateGraph(GraphState)
    
    workflow.add_node("deconstructor", deconstructor_node)
    workflow.add_node("explorer", explorer_node)
    workflow.add_node("mapper", mapper_node)
    workflow.add_node("innovator", innovator_node)
    
    workflow.add_edge(START, "deconstructor")
    workflow.add_edge("deconstructor", "explorer")
    workflow.add_edge("explorer", "mapper")
    workflow.add_edge("mapper", "innovator")
    workflow.add_edge("innovator", END)
    
    return workflow.compile()
