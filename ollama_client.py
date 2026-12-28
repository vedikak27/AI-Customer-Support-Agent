import requests                      # library for sending web requests
import config                        # our settings file


def embed(texts):                    # input: a list of strings
    r = requests.post(               # send data to Ollama
        config.OLLAMA_URL + "/api/embed",                   # embedding address
        json={"model": config.EMBED_MODEL, "input": texts}, # model and texts
        timeout=300,                 # give up after 5 minutes
    )
    r.raise_for_status()             # raise an error if the request failed
    return r.json()["embeddings"]    # one list of numbers per text


def chat(messages):                  # input: the conversation so far
    r = requests.post(
        config.OLLAMA_URL + "/api/chat",   # chat address
        json={
            "model": config.CHAT_MODEL,
            "messages": messages,
            "stream": False,               # return the whole answer at once
            "options": {"temperature": 0.1},  # low = less random answers
        },
        timeout=300,
    )
    r.raise_for_status()
    return r.json()["message"]["content"]  # just the reply text
