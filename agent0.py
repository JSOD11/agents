import json
import os

from openai import OpenAI

tools = [
    {
        "type": "function",
        "name": "add",
        "description": "Add two numbers.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "b": {"type": "number"},
            },
            "required": ["a", "b"],
            "additionalProperties": False,
        },
        "strict": True,
    }
]


def add(a, b):
    return a + b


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
            tools=tools,
        )

        print("······························\n")

        while True:
            history += response.output

            tool_calls = [
                item for item in response.output if item.type == "function_call"
            ]

            if not tool_calls:
                break

            for item in tool_calls:
                print("Item: " + item.name)
                print("Args: " + item.arguments)

                args = json.loads(item.arguments)

                if item.name == "add":
                    result = add(args["a"], args["b"])
                else:
                    result = "unknown tool"

                history.append(
                    {
                        "type": "function_call_output",
                        "call_id": item.call_id,
                        "output": json.dumps(result),
                    }
                )

            response = client.responses.create(
                model="gpt-5.5",
                instructions=instructions,
                input=history,
                tools=tools,
            )

            history += response.output

        output = response.output_text
        print(output)
        print("\n······························")


if __name__ == "__main__":
    main()
