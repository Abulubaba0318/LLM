from gpt4all import GPT4All
import gradio as gr


model_name = "Meta-Llama-3-8B-Instruct.Q4_0.gguf"

model = GPT4All(model_name, device = "cpu", allow_download = True)

'''
while True:
    prompt = input("Enter the question: ")
    output = model.generate(prompt, max_tokens = 200, temp = 0.7, repeat_penalty = 1.1)
    print(output)
'''

def chat(prompt):
    outputs = model.generate(
        prompt,
        max_tokens = 50,
        temp = 0.7,
        repeat_penalty = 1.1)

    return outputs

demo = gr.Interface(
    fn = chat,
    inputs = gr.Textbox(label = "Enter the Question: ", lines = 7),
    outputs = gr.Textbox(label = "Model Response", lines = 7)
)

demo.launch()