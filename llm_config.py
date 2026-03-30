import ollama

model = "llama3.2:1b"

def call_llm(prompt):
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "user", "content": "You are a helpful AI Research assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response['message']['content']