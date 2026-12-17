import os
from config import MAX_CHARS

schema_get_file_content = {
     "type": "function",
     "function": {
          "name": "get_file_content",
          "description": "Reads and returns the content of a specified file.",
          "parameters": {
               "type": "object",
               "properties": {
                    "file_path": {
                         "type": "string",
                         "description": "The path to the file to read.",
                    },
               },
               "required": ["file_path"],
          },
     },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
            absolute_path = os.path.abspath(working_directory)
            full_path = os.path.normpath(os.path.join(absolute_path, file_path))
            valid_target_dir = os.path.commonpath([absolute_path, full_path]) == absolute_path
            if not valid_target_dir:
                return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
            if not os.path.isfile(full_path):
                 return f'Error: File not found or is not a regular file: "{file_path}"'
            with open(full_path, "r") as f:
                 file_content = f.read(MAX_CHARS)
                 if f.read(1):
                      file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content
    except Exception as e:
         return f"Error: {e}"