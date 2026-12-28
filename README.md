# AI Customer Support Agent

## Run it (Windows, VS Code terminal)
    ollama pull llama3.2:3b
    ollama pull nomic-embed-text
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python ingest.py      (run again whenever docs change)
    python chat.py        (terminal chat)
    python web.py         (web chat at http://localhost:8000)

## How the agent works
1. ingest.py reads docs, cuts them into chunks and saves each with its embedding.
2. search.py embeds the question and finds the most similar chunks.
3. agent.py puts those chunks and recent chat into the prompt.
4. The model writes the answer. If no chunk is similar enough, a fixed reply is used.

## Which file to read, in order
config.py, ollama_client.py, ingest.py, search.py, agent.py, chat.py, web.py, index.html

## Words used
- import: borrow code   - def: make a reusable function   - for/while: repeat
- if/else: decide       - list []: ordered items          - dict {}: name and value pairs
- return: hand back a result

## Limits
A learning project: no login, one request at a time, and the model can still be wrong.
