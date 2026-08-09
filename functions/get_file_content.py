import os
from config import *

schema_get_file_content = {
	"type": "function",
	"function": {
		"name": "get_file_content",
		"description": (
			"Reads and returns the contents of a file located inside the "
			"permitted working directory."
		),
		"parameters": {
			"type": "object",
			"properties": {
				"file_path": {
					"type": "string",
					"description": (
						"Path to the file, relative to the working directory."
					),
				},
			},
			"required": ["file_path"],
			"additionalProperties": False,
		},
	},
}

def get_file_content(working_directory: str, file_path: str) -> str:
	try:
		abs_working_dir: str = os.path.abspath(working_directory)
		target_file: str = os.path.normpath(os.path.join(abs_working_dir, file_path))

		valid_target_file: bool = os.path.commonpath([abs_working_dir, target_file]) == abs_working_dir
		if not valid_target_file:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
		if not os.path.isfile(target_file):
			return f'Error: File not found or is not a regular file: "{file_path}"'

		file_content_string: str = ""
		with open(target_file, 'r') as f:
			file_content_string = f.read(MAX_CHARS)
			if f.read(1):
				file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
		return file_content_string

	except Exception as e:
		return f'Error: {e}'
