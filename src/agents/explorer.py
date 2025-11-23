from langchain_core.prompts import ChatPromptTemplate
from src.utils import get_llm
from src.state import GraphState
from duckduckgo_search import DDGS

def explorer_node(state: GraphState, config: dict = None):
    config = config or {}
    api_key = config.get("configurable", {}).get("api_key")
    llm = get_llm(api_key)
    principles = state["abstract_principles"]
    
    analogies = []
    
    for principle in principles:
        try:
            # 1. Search
            query = f"examples of {principle} in biology nature physics history"
            
            search_result = ""
            try:
                with DDGS() as ddgs:
                    results = list(ddgs.text(query, max_results=3))
                    if results:
                        search_result = "\n".join([r['body'] for r in results])
                    else:
                        search_result = "No results found."
            except Exception as e:
                search_result = f"Search failed: {str(e)}"
            
            # 2. Extract Analogy using LLM
            prompt = ChatPromptTemplate.from_template(
                """
                I searched for examples of the abstract principle "{principle}" in other domains.
                Search Result: {search_result}
                
                Extract one compelling analogy or solution from a different domain (Biology, Physics, History, etc.).
                Return it as a short description (e.g., "Ant Colony Optimization for routing").
                If nothing relevant is found, return "None".
                """
            )
            chain = prompt | llm
            response = chain.invoke({"principle": principle, "search_result": search_result})
            analogy = response.content.strip()
            
            if analogy != "None":
                analogies.append({"principle": principle, "analogy": analogy, "source": "Search"})
                
        except Exception as e:
            # Fallback if search fails
            analogies.append({"principle": principle, "analogy": "Simulated Analogy (Search Failed)", "source": "Fallback"})
            
    return {"analogies": analogies}
