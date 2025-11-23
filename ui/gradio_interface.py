
import gradio as gr
from app.chatbot import process_message
import os

# Tunisian colors & style
TUNISIA_RED = "#e7002d"
TUNISIA_WHITE = "#ffffff"
LIGHT_BEIGE = "#f5f0e6"
DARK_BLUE = "#0a2e5c"

css = f"""
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600&family=Amiri:wght@400;700&display=swap');

.gradio-container {{
    background: linear-gradient(135deg, {TUNISIA_RED} 0%, #c20024 100%);
    font-family: 'Amiri', serif;
    max-width: 1000px !important;
    margin: auto;
    border-radius: 20px;
    overflow: hidden;
    box-shadow: 0 20px 40px rgba(0,0,0,0.4);
}}

.header {{
    background: {DARK_BLUE};
    padding: 30px;
    text-align: center;
    color: white;
}}

.title {{
    font-family: 'Cinzel', serif;
    font-size: 42px;
    margin: 0;
    text-shadow: 0 4px 10px rgba(0,0,0,0.5);
}}

.subtitle {{
    font-size: 20px;
    opacity: 0.9;
    margin-top: 10px;
}}

.flag {{
    font-size: 60px;
    margin: 20px 0;
}}

.chatbot {{
    background: {LIGHT_BEIGE} !important;
    border-top: 8px solid {TUNISIA_RED};
}}

.examples {{
    background: rgba(255,255,255,0.9);
    border-radius: 12px;
    padding: 15px;
}}

.footer {{
    text-align: center;
    padding: 20px;
    color: white;
    font-size: 14px;
}}
"""

with gr.Blocks(css=css, theme=gr.themes.Soft()) as demo:
    gr.HTML(f"""
    <div class="header">
        <div class="flag">🇹🇳</div>
        <h1 class="title">Ahlan fi Tounes!</h1>
        <p class="subtitle">Your Personal AI Travel Guide to Beautiful Tunisia</p>
        <p style="margin-top:15px; opacity:0.9;">
            Tell me what you dream of — beach, desert, history, food — and I'll show you paradise!
        </p>
    </div>
    """)

    chatbot = gr.Chatbot(
        height=600,
        show_label=False,
        container=True,
        avatar_images=(
            None,
            "https://img.icons8.com/fluency/96/000000/tunisia.png"
        )
    )

    with gr.Row():
        msg = gr.Textbox(
            placeholder="Ex: 'Cheap beach in July' • 'Luxury desert adventure' • 'Je veux visiter Carthage pas cher'...",
            label="",
            container=False,
            scale=8
        )
        send_btn = gr.Button("Send 🇹🇳", variant="primary", scale=1)

    gr.Examples(
        examples=[
            ["Cheap beach vacation in summer"],
            ["Luxury desert adventure with glamping"],
            ["History tour of Carthage and El Jem"],
            ["Je veux une plage pas cher en août"],
            ["Family trip to Djerba with kids"],
            ["Best food experience in Tunis medina"],
            ["Star Wars filming locations tour"],
            ["Spa & thalasso weekend not expensive"],
        ],
        inputs=msg,
        label="Try these beautiful ideas:"
    )

    gr.HTML(f"""
    <div class="footer">
        <p>The jewel of the Mediterranean</p>
        <p>© 2025 • Alimi Yassine • AI × Tourism Project</p>
    </div>
    """)

    # Connect everything
    msg.submit(process_message, [msg, chatbot], [msg, chatbot])
    send_btn.click(process_message, [msg, chatbot], [msg, chatbot])

# For Hugging Face Spaces
if __name__ == "__main__":
    demo.launch()