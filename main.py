import os

from mistralai import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.chat.complete(
    model="mistral-5-0-flash",
    messages=[
        {
            "role": "user",
            "content": "Give me a one-sentence fun fact about Norway.",
        }
    ],
)

print(response.choices[0].message.content)
