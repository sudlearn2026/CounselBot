from groq import Groq
from backend.app.core.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Reply with: CounselBot Groq connection successful!"
        }
    ],
    temperature=0
)

print(response.choices[0].message.content)