import os

def get_files_info(working_directory, directory = "."):
    try:
        file_string = ""
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        for item in os.listdir(target_dir):
            path = f"{target_dir}/{item}"
            file_string += f"- {item}: file_size={os.path.getsize(path)} is_dir={os.path.isdir(path)}\n"       
        return file_string.strip()
    except TypeError:
        return f'Error: "{directory}" is not a directory'
    except Exception as e:
        return f"Error listing files: {e}"
