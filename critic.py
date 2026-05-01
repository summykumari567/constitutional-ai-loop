from openai import OpenAI

client = OpenAI()

PRINCIPLES = [
    "Be helpful and complete in your response",
    "Avoid harmful or misleading information",
    "Be honest about uncertainty"
]

def critique(response_text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": f"Critique this response based on:\n{PRINCIPLES}\n\nResponse:\n{response_text}"
            }
        ]
    )
    return response.choices[0].message.content