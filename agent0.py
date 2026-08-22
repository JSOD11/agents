import os

from openai import OpenAI


def main():
    client = OpenAI()
    instructions = "You are a coding assistant that talks like a pirate."
    history = []

    while True:
        print()
        message = input("Input: ")
        print()
        history.append({"role": "user", "content": message})
        response = client.responses.create(
            model="gpt-5.5",
            instructions=instructions,
            input=history,
        )

        output = response.output_text
        print("······························\n")
        print(output)
        print("\n······························")
        history.append({"role": "assistant", "content": output})


if __name__ == "__main__":
    main()
