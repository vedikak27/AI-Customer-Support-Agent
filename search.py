import json
import math                          # for square root
from pathlib import Path
import config
from ollama_client import embed


def similarity(a, b):                # cosine similarity: closer to 1 = more alike
    dot = sum(x * y for x, y in zip(a, b))       # multiply pairs and add
    len_a = math.sqrt(sum(x * x for x in a))     # length of list a
    len_b = math.sqrt(sum(y * y for y in b))     # length of list b
    return dot / (len_a * len_b) if len_a and len_b else 0.0  # avoid divide by 0


def search(question):
    path = Path(config.INDEX_FILE)
    if not path.exists():            # ingest.py has not been run
        raise SystemExit("Run 'python ingest.py' first.")
    records = json.loads(path.read_text(encoding="utf-8"))   # load saved chunks
    query = embed(["search_query: " + question])[0]          # question -> numbers
    scored = [(similarity(query, r["vector"]), r) for r in records]  # score all
    scored.sort(key=lambda pair: pair[0], reverse=True)      # best first
    return [r for score, r in scored[:config.TOP_K] if score >= config.MIN_SCORE]
