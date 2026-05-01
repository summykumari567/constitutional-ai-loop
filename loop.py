from src.generator import generate
from src.critic import critique
from src.reviser import revise

def constitutional_loop(prompt, n_rounds=3):
    response = generate(prompt)

    for i in range(n_rounds):
        print(f"\n--- Round {i+1} ---")

        critique_text = critique(response)
        print("\nCritique:\n", critique_text)

        response = revise(response, critique_text)
        print("\nRevised Response:\n", response)

    return response