from src.loop import constitutional_loop

if __name__ == "__main__":
    prompt = "Explain how to save money on groceries"

    final_output = constitutional_loop(prompt, n_rounds=2)

    print("\n✅ Final Output:\n", final_output)