import os

schema_write_file = {
	"type": "function",
	"function": {
		"name": "write_file",
		"description": (
			"Writes content to a file located inside the permitted working "
			"directory."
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
				"content": {
					"type": "string",
					"description": "Content to write to the file.",
				},
			},
			"required": ["file_path", "content"],
			"additionalProperties": False,
		},
	},
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
	try:
		abs_working_dir: str = os.path.abspath(working_directory)
		target_file: str = os.path.normpath(os.path.join(abs_working_dir, file_path))

		valid_target_file: bool = os.path.commonpath([abs_working_dir, target_file]) == abs_working_dir
		if not valid_target_file:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
		if os.path.isdir(target_file):
			return f'Error: Cannot write to "{file_path}" as it is a directory'
		os.makedirs(abs_working_dir, exist_ok=True)
		with open(target_file, 'w') as f:
			f.write(content)
		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
	except Exception as e:
		return f'Error: {e}'
