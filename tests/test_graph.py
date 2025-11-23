import unittest
from unittest.mock import MagicMock, patch
import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.state import GraphState
from src.graph import create_graph

class TestNexusAgent(unittest.TestCase):
    
    @patch('src.agents.deconstructor.ChatPromptTemplate')
    @patch('src.agents.deconstructor.get_llm')
    @patch('src.agents.explorer.ChatPromptTemplate')
    @patch('src.agents.explorer.get_llm')
    @patch('src.agents.explorer.DDGS')
    @patch('src.agents.mapper.ChatPromptTemplate')
    @patch('src.agents.mapper.get_llm')
    @patch('src.agents.innovator.ChatPromptTemplate')
    @patch('src.agents.innovator.get_llm')
    def test_graph_execution(self, 
                             mock_innovator_llm, mock_innovator_prompt,
                             mock_mapper_llm, mock_mapper_prompt,
                             mock_ddgs, 
                             mock_explorer_llm, mock_explorer_prompt,
                             mock_deconstructor_llm, mock_deconstructor_prompt):
        
        # Helper to setup chain mock
        def setup_chain_mock(mock_prompt, content):
            mock_chain = MagicMock()
            mock_response = MagicMock()
            mock_response.content = content
            mock_chain.invoke.return_value = mock_response
            # Mock the pipe operator: prompt | llm -> chain
            mock_prompt.from_template.return_value.__or__.return_value = mock_chain
            return mock_chain

        # Mock Deconstructor
        setup_chain_mock(mock_deconstructor_prompt, "- Principle A\n- Principle B")
        
        # Mock Explorer Search (DDGS)
        mock_ddgs_instance = mock_ddgs.return_value.__enter__.return_value
        mock_ddgs_instance.text.return_value = [{'body': "Search results for Principle A"}]
        
        # Mock Explorer LLM
        setup_chain_mock(mock_explorer_prompt, "Analogy A")
        
        # Mock Mapper
        setup_chain_mock(mock_mapper_prompt, "Mapped Solution A")
        
        # Mock Innovator
        setup_chain_mock(mock_innovator_prompt, "Final Proposal")
        
        # Run Graph
        graph = create_graph()
        result = graph.invoke({"problem": "Test Problem"}, config={"configurable": {"api_key": "test"}})
        
        # Assertions
        self.assertIn("abstract_principles", result)
        self.assertEqual(result["abstract_principles"], ["Principle A", "Principle B"])
        
        self.assertIn("analogies", result)
        # We expect 2 analogies because we mocked 2 principles
        self.assertEqual(len(result["analogies"]), 2)
        self.assertEqual(result["analogies"][0]["analogy"], "Analogy A")
        
        self.assertIn("mapped_solutions", result)
        self.assertEqual(result["mapped_solutions"], ["Mapped Solution A", "Mapped Solution A"])
        
        self.assertIn("final_proposal", result)
        self.assertEqual(result["final_proposal"], "Final Proposal")
        
        print("Graph execution verified successfully!")

if __name__ == '__main__':
    unittest.main()
