# Embeddings and Vector Stores with LangChain

A Jupyter notebook (`task.ipynb`) that loads a PDF, splits it into chunks, embeds the chunks with different models, and runs similarity search over them.

## Contents

| Task | Topic |
|---|---|
| Setup | Load the PDF and split it into chunks |
| 1 | OpenAI embeddings (`text-embedding-3-large`, 100 dimensions) |
| 2 | Hugging Face embeddings (`all-MiniLM-L6-v2`) |
| 3 | Comparison: OpenAI vs Hugging Face |
| 4 | Similarity search built with cosine similarity |
| 5 | Similarity search with LangChain and Chroma |
| 6 | Ollama embeddings (`embeddinggemma-2`) |
| 7 | FAISS vector store: create, save, load |
| 8 | Chroma vector store: create, persist, reload |
| 9 | Comparison: FAISS vs Chroma |
| 10 | End-to-end search pipeline with selectable backends |
| 11 | Observations on embeddings, vector databases and RAG |

## Requirements

- Python 3 and Jupyter
- [Ollama](https://ollama.com), installed and running (Tasks 6–8)
- An OpenAI API key (Tasks 1, 4, 5, 6 and 7)
- A Google API key (only for the `gemini` backend in Task 10)

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

2. Install the dependencies:

   ```bash
   pip install jupyter python-dotenv pypdf scikit-learn faiss-cpu \
       sentence-transformers langchain-community langchain-text-splitters \
       langchain-openai langchain-huggingface langchain-ollama \
       langchain-google-genai langchain-chroma
   ```

3. Create a `.env` file in the project folder. Do not commit it to version control.

   ```env
   OPENAI_API_KEY=your_openai_key
   GOOGLE_API_KEY=your_google_key
   ```

4. Download the Ollama model:

   ```bash
   ollama pull embeddinggemma-2
   ```

5. Put your PDF at `data/dummy_langchain_practice.pdf`.

## Usage

```bash
jupyter notebook task.ipynb
```

Run the cells from top to bottom, as later tasks reuse variables from earlier ones.

In Task 10, choose the backend and vector store by editing these variables:

```python
embedding_backend = "huggingface"   # openai, huggingface, ollama, gemini
vector_store_type = "faiss"         # faiss, chroma
```

The cell then prompts you for a search query and prints the two closest chunks. The `gemini` backend does not call `load_dotenv()` itself, so run an earlier cell that does, or add the call.

## Project structure

```text
.
├── task.ipynb
├── .env
├── data/
│   └── dummy_langchain_practice.pdf
├── chroma_store/       # created by Task 5
├── faiss_store/        # created by Task 7
├── chroma_store_1/     # created by Task 8
├── faiss_index/        # created by Task 10 (FAISS)
└── chroma_db/          # created by Task 10 (Chroma)
```

## Notes

- **Task 7 model mismatch:** the FAISS index is built with `ollama_embeddings` but reloaded with the OpenAI `embeddings`. Use `embeddings=ollama_embeddings` when loading, or the search will fail because the vector sizes differ.
- **Duplicate results:** rerunning the Chroma cells adds the same chunks again. Delete the store folder before rerunning.
- **FAISS loading:** `allow_dangerous_deserialization=True` loads pickled data, so only load indexes you created or trust.