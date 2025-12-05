import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import call_function
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API Key was not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Run `uv run main.py <prompt>` to chat with Gemini")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.prompt`

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    available_functions = types.Tool(
        function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file],
    )

    for _ in range(0, 20):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt
                ),
            )

            if response.usage_metadata is None:
                raise RuntimeError("Error: Failed API Request")

            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

            # 1. Append Candidates
            if response.candidates:
                for candidate in response.candidates:
                    messages.append(candidate.content)
            
            # 2. If there are function calls, run them and append results
            if response.function_calls:
                function_call_list = []
                for function_call_part in response.function_calls:
                    function_call_result = call_function(function_call_part, args.verbose)

                    result = function_call_result.parts[0].function_response.response

                    if result:
                        function_call_list.append(function_call_result.parts[0])
                        if args.verbose:
                            print(f"-> {result}")
                    else:
                        raise Exception("Error: Cannot execute function")
                    
                messages.append(types.Content(role="user", parts=function_call_list))
            
            # 3. If there are no function calls, and we have text, we're done
            if not response.function_calls and response.text:
                print("Final response:")
                print(response.text)
                break
        except Exception as e:
            print(f"Error: {e}")
            break

if __name__ == "__main__":
    main()
