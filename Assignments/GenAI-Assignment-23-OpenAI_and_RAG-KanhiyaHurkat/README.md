# Retrievers and YouTube RAG Chatbot with LangChain

A Jupyter notebook (`task_1.ipynb`) that explores LangChain retrievers and then uses them to build a Retrieval-Augmented Generation (RAG) chatbot over a YouTube video transcript.

## Table of contents

- [Overview](#overview)
- [Requirements](#requirements)
- [Setup](#setup)
- [Usage](#usage)
- [Task walkthrough](#task-walkthrough)
- [RAG pipeline](#rag-pipeline)
- [Key concepts](#key-concepts)
- [Known issues and improvements](#known-issues-and-improvements)
- [Troubleshooting](#troubleshooting)

## Overview

The notebook covers:

- Prompting an OpenAI chat model
- Retrieving documents from Wikipedia
- Similarity search, MMR, multi-query and contextual compression retrieval
- Loading and indexing a YouTube transcript
- Answering questions about the video with RAG

## Requirements

- Python 3 and Jupyter
- An OpenAI API key with access to the models below (usage is billed)
- An internet connection for OpenAI, Wikipedia and YouTube

| Model | Used in |
|---|---|
| `gpt-6-luna` | Tasks 1 and 5 |
| `gpt-4o-mini` | Tasks 6, 9 and 10 |
| `text-embedding-3-large` | Tasks 3, 4 and 5 |
| `text-embedding-3-small` | Tasks 6 and 8 |

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

2. Install the dependencies:

   ```bash
   pip install jupyter python-dotenv langchain-openai langchain-community \
       langchain-classic langchain-core langchain-text-splitters \
       faiss-cpu wikipedia youtube-transcript-api
   ```

3. Create a `.env` file in the project folder, and keep it out of version control:

   ```env
   OPENAI_API_KEY=your_openai_key
   ```

## Usage

```bash
jupyter notebook task_1.ipynb
```

Run the cells from top to bottom. Some depend on earlier ones:

- Task 1 loads the API key.
- Task 9 uses the `retriever` created in Task 8.
- Task 10 uses the `retriever` from Task 8 and the `model` from Task 9.

## Task walkthrough

| Task | Topic | What it does |
|---|---|---|
| 1 | OpenAI setup | Sends a prompt about emerging GenAI technology (temperature 0.2) |
| 2 | Wikipedia retriever | Fetches the top 3 English results for "Future of AI" |
| 3 | Vector store retriever | Splits one Wikipedia article (100 characters, 20 overlap), indexes it in FAISS and runs a similarity search |
| 4 | MMR retriever | Retrieves 4 relevant but varied chunks for "GenAI in video game" |
| 5 | Multi-query retriever | Has the LLM rephrase a question, then searches 25 sample sentences (15 relevant, 10 irrelevant) |
| 6 | Contextual compression | Extracts only the relevant text from retrieved documents and reports the size reduction |
| 7 | YouTube loader | Fetches the transcript of video `YU-RrDdyx34` and chunks it (200 characters, 30 overlap) |
| 8 | YouTube vector store | Re-chunks the transcript (500 characters, 50 overlap) and indexes it in FAISS |
| 9 | RAG chatbot | Asks for one question and answers it from the retrieved chunks |
| 10 | Evaluation | Runs 5 test questions, including an unrelated one ("Who is Rohit Sharma?") to check the fallback |
| 11 | Conceptual questions | Written answers on RAG, vector stores, MMR, multi-query and compression |

## RAG pipeline

```mermaid
flowchart LR
    A[YouTube transcript] --> B[Text splitter]
    B --> C[OpenAI embeddings]
    C --> D[(FAISS index)]
    Q[User question] --> D
    D --> E[Relevant chunks]
    E --> F[gpt-4o-mini]
    Q --> F
    F --> G[Answer]
```

The prompt tells the model to use the retrieved context and to say "I don't know" when the context is not enough.

To use a different video, change `video_id` in Task 8 (the part after `v=` in the video URL), then rerun Tasks 8 to 10. The video must have a transcript. The default fetch looks for an English one.

## Key concepts

| Technique | Use it when | Trade-off |
|---|---|---|
| Similarity search | You want the closest matches | Results can repeat each other |
| MMR | You want less repetition | May include slightly less relevant results |
| Multi-query | One phrasing might miss documents | Needs an extra LLM call |
| Contextual compression | Retrieved text contains noise | Needs LLM calls to process documents |

## Known issues and improvements

- **Typo in Task 8:** `seach_kwargs` should be `search_kwargs`. The number of results is 4 by default, but changing `k` under the misspelled name would not take effect.
- **Raw output in Tasks 9 and 10:** use `answer.content` to show only the answer text.
- **Context formatting:** the prompt receives whole document objects. Joining their text is cleaner:

  ```python
  context = "\n\n".join(doc.page_content for doc in retriever.invoke(question))
  ```

- **One question only:** Task 9 has no chat loop or conversation memory.
- **Manual evaluation:** Task 10 prints answers but does not score them.
- **No saved index:** FAISS stores are held in memory and rebuilt on each run.

## Troubleshooting

| Problem | What to check |
|---|---|
| Authentication error | `OPENAI_API_KEY` is set in `.env` and the Task 1 cell has run |
| Model not found | Your account has access to the model, or change the model name |
| `ModuleNotFoundError` | The install command ran in the same environment as the notebook kernel |
| Transcript fetch fails | The video has an English transcript. YouTube may also block requests from cloud servers |
| `NameError: retriever` or `model` | Run Tasks 8 and 9 first |