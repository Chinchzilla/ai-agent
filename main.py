import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_file_content import get_file_content, schema_get_file_content
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import schema_write_file, write_file
from prompts import system_prompt

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")


def get_args():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser.parse_args()


args = get_args()


def main():
    # Now we can access `args.prompt`
    if api_key is None:
        raise ValueError("Error: GEMINI_API_KEY not found in .env file")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]
    for _ in range(0, 20):
        try:
            response = generate_content(client, messages)
        except Exception as e:
            print(f"Error generating content: {e}")
        else:
            if response.text and not response.function_calls:
                print("Response")
                print(response.text)
                break


def generate_content(client, messages):
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ],
    )

    function_call_results = []

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if isinstance(response.candidates, list) and response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if response.usage_metadata is not None:
        if args.verbose:
            print("User prompt:", args.prompt)
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)

        if response.function_calls is not None:
            for function_call in response.function_calls:
                func_call_result = call_function(function_call, args.verbose)
                try:
                    func_call_response = func_call_result.parts[
                        0
                    ].function_response.response
                except Exception as e:
                    raise RuntimeError(
                        f"Error: calling function {function_call.name}: {e}"
                    )
                else:
                    function_call_results.append(func_call_result.parts[0])
                    if args.verbose:
                        print(f"-> {func_call_response}")

            for function_call_result in function_call_results:
                messages.append(
                    types.Content(role="user", parts=[function_call_result])
                )

    return response


def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    working_directory = "./calculator"
    result = None

    match function_call_part.name.strip().lower():
        case "get_files_info":
            result = get_files_info(working_directory, **function_call_part.args)
        case "get_file_content":
            result = get_file_content(working_directory, **function_call_part.args)
        case "run_python_file":
            result = run_python_file(working_directory, **function_call_part.args)
        case "write_file":
            result = write_file(working_directory, **function_call_part.args)
        case _:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_call_part.name,
                        response={
                            "error": f"Unknown function: {function_call_part.name}"
                        },
                    )
                ],
            )

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": result},
            )
        ],
    )


if __name__ == "__main__":
    main()
