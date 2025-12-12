from pathlib import Path

from google.genai import types


def write_file(working_directory, file_path, content):
    working_dir = Path(working_directory).resolve()
    resolve_file_path = working_dir.joinpath(file_path).resolve()

    if not resolve_file_path.is_relative_to(working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if not resolve_file_path.parent.exists():
        try:
            resolve_file_path.touch()
        except Exception as e:
            return f'Error: Failed to create file "{resolve_file_path}": {str(e)}'

    try:
        with resolve_file_path.open("w") as file:
            file.write(content)
    except Exception as e:
        return f'Error: Failed to write file "{resolve_file_path}": {str(e)}'
    else:
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overrides content of files in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file.",
            ),
        },
    ),
)
