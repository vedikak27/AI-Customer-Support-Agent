# Simple checks. Run with Ollama open, after ingest.py:  python test_agent.py
from agent import answer

for question in ["What is the refund policy?",
                 "How long is express delivery?",
                 "Who won the cricket world cup?"]:   # should be refused
    reply, _ = answer(question, [])                   # fresh memory each time
    print(f"Q: {question}\nA: {reply}\n")             # read and judge yourself
