# Medical RAG Chatbot (OpenAI + LangChain + Hugging Face + Chroma)

End-to-end medical-focused chatbot using Retrieval Augmented Generation (RAG) over your local PDFs in `data/`.

- Embeddings: Hugging Face `sentence-transformers/all-MiniLM-L6-v2`
- Vector store: Chroma (persisted in `chroma_db/`)
- LLM: OpenAI GPT (default `gpt-4o-mini`)
- Framework: LangChain
- UI: Streamlit

## Prerequisites
- Python 3.10+
- OpenAI API key
- PDFs placed in `data/` (recursive)

## Setup
```bash
# Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env to add your OPENAI_API_KEY
```

## Build the vector index
```bash
python src/ingest.py
```

## Run the chat app
```bash
streamlit run app.py
```

## Notes
- Rebuild the index after adding/changing PDFs in `data/`.
- For large corpora, adjust chunk sizes and `k` retrieval in the sidebar.
- This app provides informational content only and does not replace professional medical advice. 