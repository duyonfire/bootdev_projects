import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from functions.call_function import available_functions, call_function


def main():
	print("Hello from build-an-ai-agent!")
	load_dotenv()

	api_key = os.environ.get("OPENROUTER_API_KEY")
	if not api_key:
		raise RuntimeError("OPENROUTER_API_KEY not found")

	client = OpenAI(
		base_url="https://openrouter.ai/api/v1",
		api_key=api_key,
	)

	parser = argparse.ArgumentParser(description="Chatbot")
	parser.add_argument("user_prompt", type=str, help="User prompt")
	parser.add_argument(
		"--verbose",
		action="store_true",
		help="Enable verbose output",
	)
	args = parser.parse_args()

	messages = [
		{"role": "system", "content": system_prompt},
		{"role": "user", "content": args.user_prompt},
	]

	# OpenRouter's free model can sometimes select the wrong tool.
	# When the prompt explicitly names a function, force that function.
	function_names = [
		"get_files_info",
		"get_file_content",
		"run_python_file",
		"write_file",
	]

	tool_choice = "auto"

	for function_name in function_names:
		if function_name in args.user_prompt:
			tool_choice = {
				"type": "function",
				"function": {
					"name": function_name,
				},
			}
			break

	for _ in range(20):
		chat_completion_obj = client.chat.completions.create(
			model="openrouter/free",
			messages=messages,
			temperature=0,
			tools=available_functions,
			tool_choice=tool_choice,
		)

		message = chat_completion_obj.choices[0].message
		messages.append(message)

		if message.tool_calls:
			for tool_call in message.tool_calls:
				tool_result = call_function(tool_call, verbose=args.verbose)
				messages.append(tool_result)
		else:
			print(f'Final response:\n{message.content}')
			return 0

		if args.verbose:
			print(f"User prompt: {args.user_prompt}\n"
				f"Prompt tokens: {chat_completion_obj.usage.prompt_tokens}\n"
				f"Response tokens: {chat_completion_obj.usage.completion_tokens}")
	return 1


if __name__ == "__main__":
	main()
