import gradio as gr
from rag import process_pdf
from agent import agent

db_state = None

def upload_pdf(file):
    global db_state
    db_state = process_pdf(file)
    return "✅ PDF processed successfully!"

def chat(message, history):
    global db_state

    if history is None:
        history = []

    response = agent(message, db_state)

    new_history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": response}
    ]

    return "", new_history

with gr.Blocks() as demo:
    gr.Markdown("# 📄 Agentic RAG with PDF Upload")

    with gr.Row():
        file = gr.File(label="Upload PDF")
        upload_btn = gr.Button("Process PDF")
        status = gr.Textbox(label="Status")

    chatbot = gr.Chatbot(type="messages", height=500)
    msg = gr.Textbox(label="Ask Question")

    upload_btn.click(
        fn=upload_pdf,
        inputs=file,
        outputs=status
    )

    msg.submit(
        fn=chat,
        inputs=[msg, chatbot],
        outputs=[msg, chatbot]
    )

demo.launch()