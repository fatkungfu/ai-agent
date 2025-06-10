import os
import subprocess


def run_python_file(working_directory, file_path):
    # Convert to absolute paths
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

    # Check if file is outside working directory
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    # Check if file exists
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    # Check if file is a Python file
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        # Run the Python file
        result = subprocess.run(
            ["python", abs_file_path],
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            timeout=30,
        )

        # Prepare output
        output_parts = []

        if result.stdout:
            output_parts.append(f"STDOUT:\n{result.stdout.strip()}")

        if result.stderr:
            output_parts.append(f"STDERR:\n{result.stderr.strip()}")

        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")

        if not output_parts:
            return "No output produced."

        return "\n\n".join(output_parts)
    except subprocess.TimeoutExpired:
        return "Error: Process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"
