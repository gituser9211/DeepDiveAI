from dotenv import load_dotenv
from openai import OpenAI
#import os

load_dotenv()

#client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
client = OpenAI()
response = client.chat.completions.create(
  model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"}
    ]
)

print(response.choices[0].message.content)