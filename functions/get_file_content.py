from pathlib import Path

from google.genai import types

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    working_dir = Path(working_directory).resolve()
    resolve_file_path = working_dir.joinpath(file_path).resolve()

    if not resolve_file_path.is_relative_to(working_dir):
        return f'Error: Cannot read "{resolve_file_path}" as it is outside the permitted working directory'
    if not resolve_file_path.is_file():
        return f'Error: File not found or is not a regular file: "{resolve_file_path}"'

    try:
        with resolve_file_path.open("r") as file:
            content = file.read(MAX_CHARS)
    except Exception as e:
        return f'Error: Failed to read file "{resolve_file_path}": {str(e)}'
    else:
        if len(content) == MAX_CHARS:
            return (
                content
                + f'\n[...File "{resolve_file_path}" truncated at 10000 characters]'
            )
        return content


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Outputs content of files in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to work with, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
