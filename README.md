# Local AI Chatbot using Streamlit, Ollama and DeepSeek-R1

## 1. Project Description

This project is a simple AI chatbot developed using Python and Streamlit.

It uses Ollama to run the DeepSeek-R1 Large Language Model (LLM) locally and allows users to enter prompts and receive AI-generated responses through a web interface.

## 2. Technologies Used

- **Python:** Programming language used to develop the application.
- **Streamlit:** Used to create the chatbot web interface.
- **Ollama:** Used to run AI models locally and communicate with Python.
- **DeepSeek-R1:** Large Language Model used to generate responses.

## 3. Prerequisites

Before running this project, install the following:

1. Python 3.10 or later.
2. Ollama application.
3. DeepSeek-R1 model.
4. Required Python libraries.

## 4. Install Ollama and Download the Model

Download and install Ollama:

https://ollama.com/download

Open the terminal and download the DeepSeek-R1 model:

```powershell
ollama pull deepseek-r1:latest
```

To check installed models:

```powershell
ollama list
```

## 5. Install Python Dependencies

Open the terminal in the project folder.

Install the required libraries:

```powershell
python -m pip install -r requirements.txt
```

## 6. Run the Application

Execute the following command in the terminal:

```powershell
python -m streamlit run custom_llm_model.py
```

Streamlit will provide a local URL. Open it in your browser to access the chatbot.

## 7. Application Workflow

1. User enters a prompt in the Streamlit interface.
2. Python sends the prompt to Ollama.
3. Ollama processes the prompt using DeepSeek-R1.
4. The AI model generates a response.
5. Streamlit displays the generated response.

## 8. Project Structure

```text
Custom-LLM-Chatbot/
│
├── custom_llm_model.py
├── requirements.txt
└── README.md
```

## 9. Key Features

- Simple chatbot interface.
- Local AI model integration.
- User prompt input.
- AI-generated response display.
- Empty prompt validation.
- Basic error handling.