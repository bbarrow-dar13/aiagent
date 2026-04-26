import os

from google.genai import types

def get_file_content(working_directory, file_path):

    MAX_CHARS = 10000

    working_dir_abs = os.path.abspath(working_directory)
    #print (f"Input WorkingDir: {working_directory}")
    #print (f"WorkingDir ABS path: {working_dir_abs}")

    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    #print (f"Input FilePath: {file_path}")
    #print (f"Target FilePath: {target_file}")

    # Check if the target file falls within the absolute working directory path. Result will be True or False
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if valid_target_file == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'


    isfile_target_file = os.path.isfile(target_file)
    if isfile_target_file == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'


    try:

        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return f'Error: "{e}"...' 



schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="reads and displays the contents of the specified file, upto a limit of 10K characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Full file path of the file to read from",
            ),
        },
    ),
)

















