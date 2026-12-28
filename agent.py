from ollama_client import chat
from search import search

FALLBACK = "I don't have that information. Please contact our support team."

# The rules the model must follow. {context} is replaced by the found chunks.
SYSTEM = """You are a polite customer support agent.
Answer ONLY using the information below. If it does not contain the answer,
reply exactly: {fallback}

Information:
{context}"""


def answer(question, history):       # history: earlier messages (memory)
    # add the previous question, so "how long does it take?" can be understood
    earlier = [m["content"] for m in history if m["role"] == "user"][-1:]
    chunks = search(" ".join(earlier + [question]))   # 1. RETRIEVE
    if not chunks:                   # nothing relevant: don't let the AI guess
        reply, sources = FALLBACK, []
    else:
        context = "\n\n".join(c["text"] for c in chunks)   # 2. AUGMENT
        system = SYSTEM.format(fallback=FALLBACK, context=context)
        messages = [{"role": "system", "content": system}]
        messages += history[-6:]     # last 3 questions and answers
        messages.append({"role": "user", "content": question})
        reply = chat(messages)       # 3. GENERATE
        sources = sorted({c["source"] for c in chunks})   # files searched
    history.append({"role": "user", "content": question})     # remember question
    history.append({"role": "assistant", "content": reply})   # remember answer
    return reply, sources
