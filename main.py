import os
from dotenv import load_dotenv
from google import genai
import argparse
from prompts import system_prompt
from call_functions import available_functions, call_function

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    messages = [genai.types.Content(role="user", parts=[genai.types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(model="gemini-2.5-flash", contents=messages)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    generate_content(client, messages, args.verbose)

def generate_content(client, messages, verbose=False) -> None:
    for _ in range(20):  # Limit to 20 iterations to avoid infinite loops
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages, 
            config=genai.types.GenerateContentConfig(
                tools=[available_functions], 
                system_instruction=system_prompt
                ), 
            )

        if not response.usage_metadata:
            raise RuntimeError("No usage metadata found in response")

        for candidate in response.candidates:
            messages.append(candidate.content)

        if verbose:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")

        if response.function_calls is None or len(response.function_calls) == 0:
                print(f"Response: {response.text}")
                return  # No function calls to process, exit the loop
        
        function_results = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose)
            if function_call_result is None or function_call_result.parts is None or len(function_call_result.parts) == 0:
                raise Exception("Function result is empty")
            if function_call_result.parts[0].function_response is None:
                raise Exception("Function response is missing")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Function response content is missing")
            function_results.append(function_call_result.parts[0])
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            #messages.append(genai.types.Content(role="tool", parts=[genai.types.Part.from_function_response(function_call_result.parts[0].function_response)]))
            #generate_content(client, messages, verbose)
        
        

        messages.append(genai.types.Content(role="user", parts=function_results))
    
    print("Max iterations reached without completing the response.")
    exit(1)


if __name__ == "__main__":
    main()
