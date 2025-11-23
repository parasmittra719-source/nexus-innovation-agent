import gradio as gr
from src.graph import create_graph
import os

def innovate(problem, api_key):
    if not api_key:
        return "Please provide a Gemini API Key."
    if not problem:
        return "Please describe a problem."
    
    # Set API key in environment or config
    os.environ["GOOGLE_API_KEY"] = api_key
    config = {"configurable": {"api_key": api_key}}
    
    graph = create_graph()
    
    output_log = []
    final_proposal = ""
    
    try:
        output_log.append("🚀 **Nexus Started**\n")
        yield "\n".join(output_log)
        
        for event in graph.stream({"problem": problem}, config=config):
            for key, value in event.items():
                if key == "deconstructor":
                    principles = ", ".join(value['abstract_principles'])
                    output_log.append(f"✅ **Deconstructed**: Found principles: {principles}\n")
                elif key == "explorer":
                    output_log.append("✅ **Explored**: Found analogies:")
                    for item in value['analogies']:
                        output_log.append(f"   - *{item['principle']}* -> {item['analogy']}")
                    output_log.append("")
                elif key == "mapper":
                    count = len(value['mapped_solutions'])
                    output_log.append(f"✅ **Mapped**: Generated {count} mapped concepts.\n")
                elif key == "innovator":
                    output_log.append("✅ **Synthesized**: Final proposal ready.\n")
                    final_proposal = value["final_proposal"]
            
            yield "\n".join(output_log)
            
        final_output = "\n".join(output_log) + "\n\n---\n\n### 💡 Final Proposal\n\n" + final_proposal
        yield final_output
        
    except Exception as e:
        yield f"An error occurred: {str(e)}"

# UI Definition
with gr.Blocks(title="Nexus: Innovation Agent") as demo:
    gr.Markdown("# 🧬 Nexus: Cross-Domain Innovation Agent")
    gr.Markdown("Nexus solves problems by finding analogous solutions in unrelated domains (e.g., solving traffic with fluid dynamics).")
    
    with gr.Row():
        with gr.Column():
            api_key_input = gr.Textbox(label="Gemini API Key", type="password", placeholder="Enter your Google AI Studio Key")
            problem_input = gr.Textbox(label="Describe your problem", lines=5, placeholder="e.g., How can we improve the efficiency of hospital emergency rooms?")
            submit_btn = gr.Button("Innovate", variant="primary")
        
        with gr.Column():
            output_display = gr.Markdown(label="Nexus Output")
    
    submit_btn.click(
        fn=innovate,
        inputs=[problem_input, api_key_input],
        outputs=[output_display]
    )

if __name__ == "__main__":
    demo.launch()
