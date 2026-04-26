import os

from google.genai import types

def write_file(working_directory, file_path, content):

    working_dir_abs = os.path.abspath(working_directory)
    #print (f"Input WorkingDir: {working_directory}")
    #print (f"WorkingDir ABS path: {working_dir_abs}")

    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    #print (f"Input FilePath: {file_path}")
    #print (f"Target FilePath: {target_file}")


    # Check if the target file falls within the absolute working directory path. Result will be True or False
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if valid_target_file == False:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    isdir_target_file = os.path.isdir(target_file)
    if isdir_target_file == True:
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    
    try:
        path_parts = os.path.split(target_file)
        #print(f"Split result: {path_parts[0]} and {path_parts[1]}")
        result = os.makedirs(path_parts[0], exist_ok=True)
        #print(f"Folder check result: {result} ")
        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: "{e}"...' 


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the supplied content to the specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path","content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Full file path of the file to write to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write",
            ),
        },
    ),
)
