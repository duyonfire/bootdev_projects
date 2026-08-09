import os

schema_get_files_info = {
	"type": "function",
	"function": {
		"name": "get_files_info",
		"description": (
			"Lists files in a directory relative to the permitted working "
			"directory, including each item's size and directory status."
		),
		"parameters": {
			"type": "object",
			"properties": {
				"directory": {
					"type": "string",
					"description": (
						"Directory to list, relative to the working directory. "
						"Defaults to the working directory itself."
					),
				},
			},
			"additionalProperties": False,
		},
	},
}

def get_files_info(working_directory: str, directory: str = '.') -> str:
	try:
		# absolute working directory path
		abs_working_directory: str = os.path.abspath(working_directory)
		# absolute target directory path
		target_directory: str = os.path.normpath(os.path.join(abs_working_directory, directory))

		# check if target dir is within working dir
		# Will be True or False
		valid_target_dir: bool = os.path.commonpath([abs_working_directory, target_directory]) == abs_working_directory
		if not valid_target_dir:
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

		# if dir argument is an invalid dir
		if not os.path.isdir(target_directory):
			return f'Error: "{directory}" is not a directory'

		target_directory_contents: list[str] = os.listdir(target_directory)
		result: list[str] = []
		for item in target_directory_contents:
			filepath: str = os.path.join(target_directory, item)
			name: str = item
			size: int = os.path.getsize(filepath)
			is_dir: bool = os.path.isdir(filepath)
			result.append(f'- {name}: file_size={size} bytes, is_dir={is_dir}')
		final_result: str = '\n'.join(result)
		return final_result
	except Exception as e:
		return f'Error: {e}'
