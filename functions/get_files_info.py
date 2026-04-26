import os
from google import genai
from google.genai import types


def get_files_info(working_directory, directory="."):

    working_dir_abs = os.path.abspath(working_directory)
    #print (f"Input WorkingDir: {working_directory}")
    #print (f"WorkingDir ABS path: {working_dir_abs}")

    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    #print (f"Input Dir Param: {directory}")
    #print (f"Target Dir: {target_dir}")


    # Check if the target dir falls within the absolute working directory path. Result will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if valid_target_dir == False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'


    isdir_target_dir = os.path.isdir(target_dir)
    if isdir_target_dir == False:
        return f'Error: "{directory}" is not a directory'

    try:
        # poll the target directory
        detaillist = []
        filelist = os.listdir(target_dir)
        #print(f"Dir List: {filelist}")
        for item in filelist:
            filename = item
            #print(f"Filename: {filename}")
            itempath = os.path.normpath(os.path.join(target_dir, item))
            #print(f"Itempath: {itempath}")
            filesize = os.path.getsize(itempath)
            #print(f"Size: {filesize}")
            isdir = os.path.isdir(itempath)
            #print(f"IsDir: {isdir}")
            detaillist.append(f"  - {filename}: file_size={filesize}, is_dir={isdir}")
        return '\n'.join(detaillist)

    except Exception as e:
        return f'Error: "{e}"...' 


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)




