from langchain_core.prompts import ChatPromptTemplate
from src.utils import get_llm
from src.state import GraphState

def deconstructor_node(state: GraphState, config: dict = None):
    config = config or {}
    api_key = config.get("configurable", {}).get("api_key")
    llm = get_llm(api_key)
    problem = state["problem"]
    
    prompt = ChatPromptTemplate.from_template(
        """
        You are an expert at deconstructing complex problems into abstract principles.
        Analyze the following problem and identify the core structural, functional, or systemic challenges.
        Do not propose solutions. Focus on the *nature* of the problem.
        
        Problem: {problem}
        
        Output a list of 3-5 abstract principles (e.g., "Resource allocation under uncertainty", "Flow optimization in constrained networks").
        Return ONLY the list, one per line.
        """
    )
    
    chain = prompt | llm
    response = chain.invoke({"problem": problem})
    
    principles = [line.strip("- *") for line in response.content.split("\n") if line.strip()]
    
    return {"abstract_principles": principles}
