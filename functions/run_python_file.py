import os
import subprocess

schema_run_python_file = {
     "type": "function",
     "function": {
          "name": "run_python_file",
          "description": "writes content to a file",
          "parameters": {
               "type": "object",
               "properties": {
                    "file_path": {
                         "type": "string",
                         "description": "The file to write the content to",
                    },
                    "args": {
                        "type": "array",
                        "description": "Optional command-line arguments to pass to the script",
                        "items": {
                            "type": "string",
                        },
                    },
               },
               "required": ["file_path"],
          },
     },
}


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, file_path))
        valid_target_dir = os.path.commonpath([absolute_path, full_path]) == absolute_path
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not full_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", full_path]
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=absolute_path,
            capture_output=True,
            text=True,
            timeout=30
        )

        output = []
        if result.returncode != 0:
            output.append(f'Process exited with code {result.returncode}')
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        else:
            if result.stdout:
                output.append(f'STDOUT: {result.stdout}')
            if result.stderr:
                output.append(f'STDERR: {result.stderr}')
        return "\n".join(output)
    
    except Exception as e:
        return f"Error: executing Python file: {e}"