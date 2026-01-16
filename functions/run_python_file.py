import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if abs_file_path.endswith('.py') is False:
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=abs_working_dir,
            timeout=30
        )
        return_text = ""
        if result.stdout:
            return_text += f"\nSTDOUT:\n{result.stdout}\n"
        if result.stderr:
            return_text += f"\nSTDERR:\n{result.stderr}\n"
        if return_text == "":
            return_text = "No output produced\n"
        if result.returncode != 0:
            return_text += f"Process exited with code {result.returncode}\n"
        if result.returncode != 0:
            return f"Error executing file:\n{result.stderr}"

        return return_text
    except Exception as e:
        return f"Error: executing Python file: {str(e)}"