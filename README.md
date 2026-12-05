# RAG Demo

A small Retrieval-Augmented Generation (RAG) app. Upload a PDF, retrieve relevant text from it, and ask questions using a Groq-hosted language model.

## Features

- Upload a PDF and split its pages into overlapping text chunks.
- Create embeddings with `sentence-transformers/all-MiniLM-L6-v2`.
- Store and retrieve chunks using Chroma.
- Generate answers with Groq.

## Requirements

- Python 3 and `pip`
- A Groq API key to ask questions
- Internet access on first run to install dependencies and download the embedding model

## Run on Linux

Open a terminal in the project directory and run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env_example .env
```

Edit `.env` and replace the placeholder with your Groq API key:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Start the app:

```bash
streamlit run app.py --server.fileWatcherType=poll
```

## Run on Windows

Open PowerShell in the project directory and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env_example .env
```

Edit `.env` (for example, with `notepad .env`) and replace the placeholder with your Groq API key:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Start the app:

```powershell
streamlit run app.py
```

If PowerShell prevents virtual environment activation, either allow it for the current PowerShell process and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Or use Command Prompt instead, activating with:

```bat
.venv\Scripts\activate.bat
```

Then run the same `python -m pip install -r requirements.txt` and `streamlit run app.py` commands from that Command Prompt.

## Using the app

Streamlit opens the app in your browser, usually at <http://localhost:8501>. Upload a PDF, enter a question, and wait for the answer. The Groq API key is needed when asking a question; uploading and processing a PDF alone does not call Groq.

The embedding model is downloaded the first time it is needed. Chroma stores its local vector database in `chroma_db/`.

To stop the app, press `Ctrl+C` in the terminal where Streamlit is running.

## Troubleshooting

- **`streamlit` command not found:** Activate the virtual environment and install dependencies with `python -m pip install -r requirements.txt`.
- **Missing Groq key:** Check that `.env` is in the project directory and contains `GROQ_API_KEY=...`. Restart Streamlit after changing the file.
- **Linux virtual environment creation fails:** Install your distribution's Python `venv` package, then recreate the environment.
- **Model download fails:** Check your internet connection and rerun the app.
