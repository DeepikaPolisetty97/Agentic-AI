
"""
Local AI Chatbot using Streamlit, Ollama, and DeepSeek-R1.

Run the blow in terminal:
    python -m streamlit run custom_llm_model.py
"""

import streamlit as st
from ollama import Client, ResponseError


# Configure the Streamlit page.
st.set_page_config(
    page_title="Local AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Connect Python to the Ollama application running locally.
client = Client(host="http://localhost:11434")

# Name of the AI model installed through Ollama.
MODEL_NAME = "deepseek-r1:latest"


# Display the chatbot title and description.
st.title("Local AI Chatbot")
st.caption("Chat with DeepSeek-R1 running locally on your computer.")


# Allow the user to enter a question or instruction.
prompt = st.text_area(
    "Enter your prompt",
    height=180,
    placeholder="Ask me anything..."
)


# Generate a response when the user clicks the button.
if st.button("Generate Response", type="primary"):

    # Check whether the user entered a prompt.
    if not prompt.strip():
        st.warning("Please enter a prompt.")

    else:
        try:
            # Display a loading message while the AI generates its answer.
            with st.spinner("Generating response..."):

                response = client.chat(
                    model=MODEL_NAME,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt.strip()
                        }
                    ]
                )

            # Display the AI-generated answer.
            st.success("Response generated successfully.")
            st.markdown(response["message"]["content"])

        except Exception as error:
            st.error("Could not connect to Ollama.")
            st.write(f"Technical details: {error}")
            st.info("Make sure the Ollama application is installed and running.")
