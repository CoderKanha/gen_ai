# Google Ollama Chatbot

A simple question-and-answer chatbot built with Streamlit and LangChain. It runs Google's Gemma 3 model (`gemma3:1b`) through Ollama.

## Features

- Type a question in a web page and get the model's answer
- Runs the model on your own machine, with no API key needed

Each question is answered on its own. The app does not remember earlier messages.

## Requirements

- Python 3
- [Ollama](https://ollama.com), installed and running

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

2. Install the dependencies:

   ```bash
   pip install streamlit python-dotenv langchain-community
   ```

3. Download the model:

   ```bash
   ollama pull gemma3:1b
   ```

## Usage

Save the code as `app.py`, then run:

```bash
streamlit run app.py
```

Open the address shown in the terminal (usually `http://localhost:8501`), enter a question and press Enter.

## How it works

1. `load_dotenv()` loads any variables in a `.env` file. The file is optional here.
2. `Ollama(model="gemma3:1b")` connects to the local model.
3. `st.text_input` takes your question.
4. `model.invoke()` generates the answer, and `st.write` displays it.

## Troubleshooting

- **Connection error:** check that Ollama is running (`ollama serve`).
- **Model not found:** run `ollama pull gemma3:1b`.