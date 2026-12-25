import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_work_dir, file_path))

        if os.path.commonpath([abs_work_dir, target_file_path]) != abs_work_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(name=os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w") as file:
            file.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: writing file '{e}'"


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write content to a file for the provided file path.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path for file to which content will be written, this path will be relative to the working directory.",
                },
                "content": {
                    "type": "string",
                    "description": "The content that will be writted to the file.",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}
