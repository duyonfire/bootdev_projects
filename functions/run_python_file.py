import os
import subprocess

schema_run_python_file = {
	"type": "function",
	"function": {
		"name": "run_python_file",
		"description": (
			"Executes a Python file located inside the permitted working "
			"directory and returns its output."
		),
		"parameters": {
			"type": "object",
			"properties": {
				"file_path": {
					"type": "string",
					"description": (
						"Path to the Python file, relative to the working directory."
					),
				},
				"args": {
					"type": "array",
					"items": {
						"type": "string",
					},
					"description": (
						"Optional command-line arguments to pass to the Python file."
					),
				},
			},
			"required": ["file_path"],
			"additionalProperties": False,
		},
	},
}

def run_python_file(
   working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
	try:
		abs_working_dir: str = os.path.abspath(working_directory)
		target_file: str = os.path.normpath(os.path.join(abs_working_dir, file_path))

		valid_target_file: bool = os.path.commonpath([abs_working_dir, target_file]) == abs_working_dir
		if not valid_target_file:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
		if not os.path.isfile(target_file):
			return f'Error: "{file_path}" does not exist or is not a regular file'
		if target_file[-3:] != ".py":
			return f'Error: "{file_path}" is not a Python file'

		command = ["python", target_file]
		if args:
			command.extend(args)

		completed_process = subprocess.run(command,
							capture_output=True,
	   						text=True,
	   						cwd=abs_working_dir,
	   						timeout=30)

		result: list[str] = []
		if completed_process.returncode != 0:
			result.append("Process exited with code {completed_process.returncode}")

		if completed_process.stdout:
			result.append(f"STDOUT:\n{completed_process.stdout}")

		if completed_process.stderr:
			result.append(f"STDERR:\n{completed_process.stderr}")

		if not (completed_process.stdout or completed_process.stderr):
			result.append("No output produced")
		return "\n".join(result)
	except Exception as e:
		return f"Error: executing Python file: {e}"

