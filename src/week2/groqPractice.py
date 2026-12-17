
import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. Load environment variables from .env
load_dotenv()

# 2. Get the API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# 3. Create Groq client using OpenAI SDK
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# 4. Send a request to Groq
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful AI engineering tutor."
        },
        {
            "role": "user",
            "content": "Explain what an LLM is in simple terms."
        }
    ],
    temperature=0.7,
    max_tokens=300
)

# 5. Print the response
print("\nGroq Response:")
print(response.choices[0].message.content)

# 6. Print token usage
print("\nToken Usage:")
print(response.usage)
