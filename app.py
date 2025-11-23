from ui.gradio_interface import demo

if __name__ == "__main__":
    demo.launch(share=True, server_name="0.0.0.0", server_port=7860)