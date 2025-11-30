from ollama import chat
import gradio as gr

model_name = "llama3"

def chat_model(prompt):
    outputs = chat(
        model = model_name,
        messages = [{"role":"user","content":prompt}],
        options = {
            "temperature": 0.4,
            "num_predict": 100,
            "repeat_penalty": 1.1
        }
    )

    return outputs["message"]["content"]

demo = gr.Interface(
    fn = chat_model,
    inputs = gr.Textbox(label = "Enter The Questions: ", lines = 10),
    outputs = gr.Textbox(label = "Model Response", lines = 10)
)

demo.launch()
