from openai import OpenAI

client = OpenAI()

def revise(original, critique_text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": f"""
Improve this response using critique:

Critique:
{critique_text}

Original:
{original}
"""
            }
        ]
    )
    return response.choices[0].message.content