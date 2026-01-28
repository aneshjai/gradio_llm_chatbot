import gradio as gr
from huggingface_hub import HfFolder

def add_numbers(Num1, Num2):
    return Num1 + Num2


#my Testing
def combine_data(text1, text2):
    return str( f"Hello {text1}, Welcome to the {text2} Departmnet. All the best")

# Define the interface
# demo = gr.Interface(
#     fn=add_numbers, 
#     inputs=[gr.Number(), gr.Number()], # Create two numerical input fields where users can enter numbers
#     outputs=gr.Number() # Create numerical output fields
# )

demo = gr.Interface(
    fn=combine_data, 
    inputs=[gr.Textbox(label="Youer Name "),
     gr.Textbox(label="Your department")], # Create two numerical input fields where users can enter numbers
    outputs="text" # Create numerical output fields
)


# Launch the interface
demo.launch(server_name="127.0.0.1", server_port= 7860)