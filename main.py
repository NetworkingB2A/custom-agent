import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function


load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("API key not found... Exiting")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()




messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
client = genai.Client(api_key=api_key)
for _ in range(20):


    content = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=messages, 
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
            )
        )
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {content.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {content.usage_metadata.candidates_token_count}")
    function_results = []
    
    for candidate in content.candidates:
        messages.append(candidate.content)
    if not content.function_calls:
    # print final response text
        print("Final response:")
        print(content.text)
        break
    if content.function_calls:
        for function_call in content.function_calls:
            function_call_result = call_function(function_call)
            if not function_call_result.parts:
                raise Exception("parts not populated")
            if type(function_call_result.parts[0].function_response) != type(types.FunctionResponse()):
                raise Exception("function response object missing")
            if not function_call_result.parts[0].function_response.response:
                raise Exception("function response missing")
            function_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    if function_results:
        messages.append(
            types.Content(
                role="user",
                parts=function_results,
        )
    )



else:
    print("Reached max iterations without a final response.")
    sys.exit(1)

