import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

def main():

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError ("Failed to get API Key")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose oputput")
    args = parser.parse_args()
    # This will available as args.user_prompt

    # filter the user_prompt from ags into messages so we can add a role
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)

    # loop until the agent doesn't need to iterate anymore, with a limit to stop
    # it running for every and burning tokens.
    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages, 
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt, 
                temperature=0
                ),
        )
        if response.text is None and response.function_calls is None:
            raise RuntimeError("Failed to get response")

        if response.usage_metadata is None:
            raise RuntimeError("Failed to get metadata")
        
        if response.candidates is None:
            raise RuntimeError("Failed to get candidates")

        for candidate in response.candidates:
            messages.append(candidate.content)

        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.function_calls is None:
            print(response.text)
            return
        else:
            function_results_list = []
            for function_call in response.function_calls:

                function_call_result = call_function(function_call)
                if len(function_call_result.parts) == 0:
                    raise Exception ("result parts is empty")
                
                if function_call_result.parts[0].function_response is None:
                    raise Exception ("result part 0 function_response is None")
                
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception ("result part 0 function_response.response is None")
                
                function_results_list.append(function_call_result.parts[0])

                messages.append(types.Content(role="user", parts=function_results_list))

                if args.verbose == True:
                    print(f" -> {function_call_result.parts[0].function_response.response}")


    # if we're here, we ran through the maximum set of loops but didn't get a response
    print("Max loops exceeded before reaching a response")
    exit(1)


if __name__ == "__main__":
    main()
