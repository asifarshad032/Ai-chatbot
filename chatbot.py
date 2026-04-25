import ollama

def chatbot(prompt):
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Chatbot band ho gaya")
        break

    reply = chatbot(user)
    print("Bot:", reply)