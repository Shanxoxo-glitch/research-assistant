# Research Assistant

A lightweight Streamlit app that uses LangChain + OpenRouter-compatible chat models to summarize user input.

## Overview

This project contains:

- A Streamlit UI (`streamlit_prompt_ui.py`) for entering text and generating a concise response.
- A simple script (`temperature.py`) to test model invocation from the command line.
- Python dependencies in `requirements.txt`.

The app currently uses `ChatOpenAI` from `langchain-openai` with an OpenRouter base URL.

## Project Structure

```
.
|-- .env
|-- requirements.txt
|-- streamlit_prompt_ui.py
|-- temperature.py
|-- package.json
```

## Prerequisites

- Python 3.10+ (project currently runs on Python 3.13 in the local setup)
- `pip`
- An OpenRouter API key (or OpenAI API key)

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install Python dependencies:

```powershell
pip install -r requirements.txt
pip install streamlit torchvision
```

Why `torchvision`?
- Some `transformers` imports used by dependency scanning can require `torchvision`.

3. Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY="your_key_here"
```

Optional fallback:

```env
OPENAI_API_KEY="your_key_here"
```

## Run the App

Use the virtual-environment Python to avoid PATH issues:

```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_prompt_ui.py
```

Then open the local URL shown by Streamlit (usually `http://localhost:8501`).

## How It Works

1. Loads environment variables from `.env`.
2. Reads `OPENROUTER_API_KEY` (or `OPENAI_API_KEY`).
3. Builds a `ChatOpenAI` client with OpenRouter base URL.
4. Sends user input to the model when **Summarize** is clicked.

## Troubleshooting

### 1. `streamlit` command not recognized

Run Streamlit via the venv Python:

```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_prompt_ui.py
```

### 2. `OpenAIError: The api_key client option must be set`

- Ensure `.env` exists in the project root.
- Ensure `OPENROUTER_API_KEY` or `OPENAI_API_KEY` is set.
- Restart Streamlit after updating `.env`.

### 3. `ModuleNotFoundError: No module named 'torchvision'`

Install missing package:

```powershell
pip install torchvision
```

## Security Notes

- Do not commit `.env` to public repositories.
- If a key is exposed, rotate it immediately in your provider dashboard.

## Future Improvements

- Add prompt templates and role-based prompting.
- Add response history in the Streamlit UI.
- Add unit tests for model configuration and env loading.
- Add deployment instructions (Streamlit Community Cloud or Docker).
