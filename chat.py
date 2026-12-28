from agent import answer             # the brain of the project

history = []                         # memory starts empty
print("Ask a question (type exit to quit)")
while True:                          # repeat until the user quits
    question = input("\nYou: ").strip()      # read what was typed
    if question.lower() == "exit":
        break                        # leave the loop
    if not question:
        continue                     # ignore empty lines
    reply, sources = answer(question, history)
    print("Bot:", reply)
    if sources:
        print("Searched in:", ", ".join(sources))
