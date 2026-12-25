import os
from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_work_dir, file_path))

        if os.path.commonpath([abs_work_dir, target_file_path]) != abs_work_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        file_content: str = ""
        with open(target_file_path, "r") as file:
            file_content = file.read(MAX_CHARS)
            if file.read(1):
                file_content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )

        return file_content

    except Exception as e:
        return f"Error: reading file '{file_path}': {e}"


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Print contents in a file for the provided file path.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path for file to list the content for which will be relative to the working directory.",
                },
            },
            "required": ["file_path"],
        },
    },
}
