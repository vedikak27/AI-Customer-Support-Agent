# All settings live here, so you change them in one place.
OLLAMA_URL = "http://localhost:11434"   # where Ollama listens on your PC
CHAT_MODEL = "llama3.2:3b"              # model that writes the answers
EMBED_MODEL = "nomic-embed-text"        # model that turns text into numbers
DOCS_FOLDER = "docs"                    # your company documents go here
INDEX_FILE = "index.json"               # saved chunks and their numbers
CHUNK_SIZE = 500                        # maximum characters in one chunk
TOP_K = 3                               # how many chunks to give the model
MIN_SCORE = 0.5                         # weaker matches are ignored (tune this)
