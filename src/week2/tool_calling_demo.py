from src.week2.llm_clients.gemini_client import GeminiClient
from google.genai import types

def convert_currency(
    amount: float,
    from_currency: str,
    to_currency: str
) -> float:

    exchange_rates = {
        ("GBP", "INR"): 110.0,
        ("INR", "GBP"): 1 / 110.0,
    }

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    rate = exchange_rates.get((from_currency, to_currency))

    if rate is None:
        raise ValueError("Unsupported currency conversion")

    return amount * rate
currency_tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="convert_currency",
            description="Convert an amount from one currency to another.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "amount": types.Schema(
                        type=types.Type.NUMBER,
                        description="Amount to convert"
                    ),
                    "from_currency": types.Schema(
                        type=types.Type.STRING,
                        description="Source currency code"
                    ),
                    "to_currency": types.Schema(
                        type=types.Type.STRING,
                        description="Target currency code"
                    ),
                },
                required=[
                    "amount",
                    "from_currency",
                    "to_currency"
                ],
            ),
        )
    ]
)


def main() -> None:
    gemini = GeminiClient()

    prompt = """
    Analyze this job posting:

    Python AI Engineer — London
    Salary: GBP 65,000 - GBP 80,000.

    Convert both the minimum and maximum salary to INR.
    You MUST use the convert_currency tool for the conversion.
    Explain the result after receiving the tool output.
    """

    # Step 1: Send prompt and tool declaration to Gemini
    response = gemini.client.models.generate_content(
        model=gemini.model,
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[currency_tool]
        ),
    )

    # Step 2: Check whether Gemini requested a tool
    function_calls = response.function_calls

    if not function_calls:
        print("Gemini did not request any tool.")
        print(response.text)
        return

    print(f"Gemini requested {len(function_calls)} tool call(s).")

    # Step 3: Execute the requested Python functions
    function_response_parts = []

    for function_call in function_calls:

        print(f"\nTool requested: {function_call.name}")
        print(f"Arguments: {function_call.args}")

        if function_call.name == "convert_currency":

            result = convert_currency(**function_call.args)

            print(f"Tool result: {result}")

            function_response_parts.append(
                types.Part.from_function_response(
                    name=function_call.name,
                    response={"result": result},
                )
            )

    # Step 4: Send tool results back to Gemini
    conversation = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)],
        ),
        response.candidates[0].content,
        types.Content(
            role="user",
            parts=function_response_parts,
        ),
    ]

    # Step 5: Gemini generates the final answer
    final_response = gemini.client.models.generate_content(
        model=gemini.model,
        contents=conversation,
    )

    print("\nFinal Gemini Response:")
    print(final_response.text)


if __name__ == "__main__":
    main()
