import subprocess
from pathlib import Path

from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    work_dir = Path(working_directory).resolve()
    resolve_file_path = work_dir.joinpath(file_path).resolve()

    if not resolve_file_path.is_relative_to(work_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not resolve_file_path.is_file():
        return f'Error: File "{file_path}" not found.'
    if resolve_file_path.suffix != ".py":
        return f'Error: "{file_path}" is not a Python file.'

    try:
        command_result = subprocess.run(
            ["python", str(resolve_file_path)] + args,
            cwd=work_dir,
            timeout=30,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except Exception as e:
        return f"Error: executing Python file: {e}"
    else:
        if command_result.returncode != 0:
            return f"Error: Process exited with code {command_result.returncode}"
        elif (
            not command_result.stdout.decode().strip()
            and not command_result.stderr.decode().strip()
        ):
            return "Error: No output produced"

        return (
            f"STDOUT: {command_result.stdout.decode().strip()}"
            f"\nSTDERR: {command_result.stderr.decode().strip()}"
        )


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to run.",
            ),
        },
    ),
)
