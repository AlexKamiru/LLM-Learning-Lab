from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    temperature=0.3,
    messages=[
        {
            "role": "system",
            "content": "You are a customer service assistant."
        },
        {
            "role": "user",
            "content": "Explain what a refund policy is."
        }
    ]
)

print(response.choices[0].message.content)
