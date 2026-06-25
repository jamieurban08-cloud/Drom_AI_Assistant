import ollama

print("Jarvis v0.2 starting... (AI mode enabled)")

while True:
    user = input("You: ")

    if user.lower() in ["quit", "exit", "stop"]:
        print("Jarvis: Shutting down.")
        break

    response = ollama.chat(
        model="llama3.1",
        messages=[
            {"role": "user", "content": user}
        ]
    )

    print("Jarvis:", response["message"]["content"])