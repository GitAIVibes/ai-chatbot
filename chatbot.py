import ollama

MODEL="phi3" 

print("\n AI Chatbot (Ollama) Started! Type 'exit' to quit.\n")

messages =[
    {"role": "system", "content": "You are a helpful assistant."}
]

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    
    messages.append({"role": "user", "content": user_input})
    
    try:    
        response = ollama.chat(model=MODEL, messages=messages)
        print(response)
    
        reply = response['message']['content']

        print(f"AI: {reply}\n")

    except Exception as e:
        print(f"Error: {e}\n")