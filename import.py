import sys
print(sys.executable)
from openai import OpenAI

client = OpenAI(
    api_key="sk-RKn3c2qRbZZSHu1pCpP6U7wDdasJGlG2fgZO3t8QpDMzpaOL",
    base_url="https://www.DMXapi.com/v1/"
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "周树人和鲁迅是兄弟吗？",
        }
    ],
    model="gpt-4o-mini-2024-07-18"
)

print(chat_completion)
