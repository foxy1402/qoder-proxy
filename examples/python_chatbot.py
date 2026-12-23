"""Interactive streaming chatbot using the Qoder OpenAI-compatible proxy."""

import os

from openai import OpenAI


api_key = os.getenv("PROXY_API_KEY")
if not api_key:
    raise SystemExit("Set PROXY_API_KEY to the proxy API key.")

client = OpenAI(
    base_url=os.getenv(
        "QODER_PROXY_BASE_URL", "http://localhost:3000/v1"
    ),
    api_key=api_key,
)
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
]

print("Chat with Qoder. Enter /exit to quit.")
while True:
    user_text = input("You: ").strip()
    if user_text.lower() in {"/exit", "/quit"}:
        break
    if not user_text:
        continue

    messages.append({"role": "user", "content": user_text})
    print("Assistant: ", end="", flush=True)
    answer = []
    stream = client.chat.completions.create(
        model="auto",
        messages=messages,
        stream=True,
    )
    for chunk in stream:
        text = chunk.choices[0].delta.content
        if text:
            print(text, end="", flush=True)
            answer.append(text)
    print()
    messages.append({"role": "assistant", "content": "".join(answer)})
    messages = messages[:1] + messages[-10:]
