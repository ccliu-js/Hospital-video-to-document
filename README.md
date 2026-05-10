# video2document

A simple demo project for analyzing hospital conversation records.

This project explores how to convert doctor-patient conversations into structured medical information, including:

- medical records
- disease progression timelines
- graph-structured medical relationships

The current implementation uses:

- Vosk for offline speech recognition
- GPT4All for local LLM inference
- WeasyPrint for document generation

This repository is only an experimental demo.

---

# Quick Start

Install uv:

curl -LsSf https://astral.sh/uv/install.sh | sh

Clone project:

git clone <your-repo-url>
cd video2document

Create virtual environment:

uv venv

Activate environment:

source .venv/bin/activate

Install dependencies:

uv sync

Run project:

python main.py

---

# Project Structure

video2document/
├── main.py
├── src/
├── resource/
├── output/
├── pyproject.toml
└── uv.lock

resource/ and output/ keep only directory structure in git.

---

# Requirements

- Python >= 3.10
- Linux recommended
- CUDA optional

# Resources
- Vosk model:
https://alphacephei.com/vosk/models/vosk-model-small-cn-0.22.zip

- GPT4All model:
https://huggingface.co/RichardErkhov/nomic-ai_-_gpt4all-falcon-gguf/blob/main/gpt4all-falcon.Q4_1.gguf

- QianWen model:
https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF/tree/293ca9a10157b0e5fc5cb32af8b636a88bede891?utm_source=chatgpt.com