from pathlib import Path

from google.genai import types


def get_files_info(working_directory, directory="."):
    working_dir = Path(working_directory).resolve()
    directory_path = Path.joinpath(working_dir, directory).resolve()

    if not directory_path.is_dir():
        return f'Error: "{directory}" is not a directory'
    if not directory_path.is_relative_to(working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    files_in_directory = [
        f"- {file.name}: file_size={file.stat().st_size} bytes, is_dir={file.is_dir()}"
        for file in directory_path.iterdir()
    ]

    return "\n".join(files_in_directory)


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to get informations about.",
            ),
        },
    ),
)
