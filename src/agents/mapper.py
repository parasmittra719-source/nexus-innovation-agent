from langchain_core.prompts import ChatPromptTemplate
from src.utils import get_llm
from src.state import GraphState

def mapper_node(state: GraphState, config: dict = None):
    config = config or {}
    api_key = config.get("configurable", {}).get("api_key")
    llm = get_llm(api_key)
    problem = state["problem"]
    analogies = state["analogies"]
    
    mapped_solutions = []
    
    for item in analogies:
        principle = item["principle"]
        analogy = item["analogy"]
        
        prompt = ChatPromptTemplate.from_template(
            """
            Problem: {problem}
            Abstract Principle: {principle}
            Analogy from another domain: {analogy}
            
            Map this analogy back to the original problem. How can we apply the mechanism of the analogy to solve the user's problem?
            Be creative but practical.
            """
        )
        
        chain = prompt | llm
        response = chain.invoke({"problem": problem, "principle": principle, "analogy": analogy})
        mapped_solutions.append(response.content.strip())
        
    return {"mapped_solutions": mapped_solutions}
