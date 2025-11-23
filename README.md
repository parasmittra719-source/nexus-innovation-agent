# Nexus: Cross-Domain Innovation Agent 🧬

**Nexus** is an AI agent that solves problems by finding analogous solutions in unrelated domains (Biomimicry, Physics, History). Built for the **Kaggle AI Agents Capstone**.

## 🚀 How It Works
Nexus uses a **Multi-Agent** workflow powered by **LangGraph** and **Gemini**:
1.  **Deconstructor**: Abstracts the problem into core principles.
2.  **Explorer**: Searches for these principles in nature and science.
3.  **Mapper**: Maps external solutions back to your problem.
4.  **Innovator**: Synthesizes a concrete proposal.

## 🛠️ Tech Stack
-   **Python 3.9+**
-   **LangGraph** (Orchestration)
-   **Google Gemini 2.0 Flash** (LLM)
-   **DuckDuckGo Search** (Tool)
-   **Gradio** (UI)

## 📦 Installation

1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set your API Key:
    ```bash
    # Create a .env file or enter it in the UI
    export GOOGLE_API_KEY=your_key_here
    ```

## ▶️ Usage

Run the Gradio app:
```bash
python app.py
```
Open your browser to the local URL (e.g., `http://127.0.0.1:7860`).

## 🧪 Testing
Run the verification suite:
```bash
python tests/test_graph.py
```
