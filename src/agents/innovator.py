from langchain_core.prompts import ChatPromptTemplate
from src.utils import get_llm
from src.state import GraphState

def innovator_node(state: GraphState, config: dict = None):
    config = config or {}
    api_key = config.get("configurable", {}).get("api_key")
    llm = get_llm(api_key)
    problem = state["problem"]
    mapped_solutions = state["mapped_solutions"]
    
    solutions_text = "\n\n".join([f"- {s}" for s in mapped_solutions])
    
    prompt = ChatPromptTemplate.from_template(
        """
        You are the Innovator. You have gathered cross-domain solutions for a problem.
        
        Problem: {problem}
        
        Proposed Cross-Domain Solutions:
        {solutions_text}
        
        Synthesize these into a single, cohesive, innovative proposal.
        Structure it as:
        1. **The Core Insight**: What is the main breakthrough idea?
        2. **The Mechanism**: How does it work (drawing from the analogies)?
        3. **Implementation**: Concrete steps to apply this.
        """
    )
    
    chain = prompt | llm
    response = chain.invoke({"problem": problem, "solutions_text": solutions_text})
    
    return {"final_proposal": response.content}
