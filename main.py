import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse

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

    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages
    )
    if response.text is None:
        raise RuntimeError("Failed to get response")

    if response.usage_metadata is None:
        raise RuntimeError("Failed to get metadata")

    if args.verbose == True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    print(response.text)




if __name__ == "__main__":
    main()
