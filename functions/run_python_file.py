import os, subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_work_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_work_dir, file_path))

        if os.path.commonpath([abs_work_dir, abs_file_path]) != abs_work_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]
        if args:
            command.extend(args)

        run_command = subprocess.run(
            command, cwd=abs_work_dir, capture_output=True, text=True, timeout=30
        )

        output_str: list[str] = []

        if run_command.returncode != 0:
            output_str.append(f"Process exited with code {run_command.returncode}")
        if not run_command.stdout and not run_command.stderr:
            output_str.append("No output produced")
        if run_command.stdout:
            output_str.append(f"STDOUT: {run_command.stdout}")
        if run_command.stderr:
            output_str.append(f"STDERR:: {run_command.stderr}")

        return "\n".join(output_str)

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a Python file with the provided file path and optional arguments.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path for Python file to run will be relative to the working directory.",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of optinal arguments that may be provided when running the python file",
                },
            },
            "required": ["file_path"],
        },
    },
}
