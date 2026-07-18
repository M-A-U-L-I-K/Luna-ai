import os
import shutil
import glob

def _get_full_path(path_keyword: str) -> str:
    """Converts keywords like 'desktop' or 'documents' to full system paths."""
    # os.path.expanduser('~') gets the path to the current user's home directory
    if path_keyword.lower() == 'desktop':
        return os.path.join(os.path.expanduser('~'), 'Desktop')
    if path_keyword.lower() == 'documents':
        return os.path.join(os.path.expanduser('~'), 'Documents')
    if path_keyword.lower() == 'downloads':
        return os.path.join(os.path.expanduser('~'), 'Downloads')
    # If it's not a keyword, assume it's already a valid path
    return path_keyword

def create_folder(folder_name: str, path: str) -> str:
    """Creates a new folder at a specified path."""
    try:
        full_path = os.path.join(_get_full_path(path), folder_name)
        if not os.path.exists(full_path):
            os.makedirs(full_path)
            return f"✅ Successfully created folder '{folder_name}' on the {path}."
        else:
            return f"⚠️ Folder '{folder_name}' already exists on the {path}."
    except Exception as e:
        return f"❌ Error creating folder: {str(e)}"

def check_item_for_deletion(item_name: str, path: str) -> str:
    """Checks if a file/folder exists and returns its full path or an error message."""
    try:
        full_path = os.path.join(_get_full_path(path), item_name)
        if not os.path.exists(full_path):
            return f"⚠️ Could not find '{item_name}' on the {path} to delete."
        # On success, return the full, verifiable path
        return full_path
    except Exception as e:
        return f"❌ Error checking item for deletion: {str(e)}"

def perform_actual_delete(full_path: str) -> str:
    """Deletes the item at the given full path. This is the final, destructive step."""
    try:
        item_name = os.path.basename(full_path)
        if os.path.isfile(full_path):
            os.remove(full_path)
            return f"🗑️ Successfully deleted file '{item_name}'."
        elif os.path.isdir(full_path):
            shutil.rmtree(full_path) # This deletes a folder and all its contents
            return f"🗑️ Successfully deleted folder '{item_name}' and all its contents."
        else:
            return f"❓ '{item_name}' is not a file or folder."
    except Exception as e:
        return f"❌ Error during final deletion: {str(e)}"

def find_files(file_query: str, search_path: str) -> str:
    """Finds files matching a query (e.g., '*.pdf' or 'report.docx') in a path."""
    try:
        full_search_path = _get_full_path(search_path)
        found_files = []
        # os.walk goes through the directory and all its subdirectories
        for root, dirs, files in os.walk(full_search_path):
            # glob.glob helps match filenames with wildcards like '*'
            for file in glob.glob(os.path.join(root, file_query)):
                found_files.append(file)

        if not found_files:
            return f"🧐 No files found matching '{file_query}' on the {search_path}."
        
        response = f"🔎 Found {len(found_files)} matching files:\n"
        for f in found_files[:5]: # Limit to showing the first 5 results
             response += f"- {os.path.basename(f)}\n"
        if len(found_files) > 5:
            response += f"...and {len(found_files) - 5} more."
            
        return response
    except Exception as e:
        return f"❌ Error finding files: {str(e)}"

def move_item(item_name: str, source_path: str, dest_path: str) -> str:
    """Moves a file or folder from a source to a destination."""
    try:
        source_full_path = os.path.join(_get_full_path(source_path), item_name)
        dest_full_path = os.path.join(_get_full_path(dest_path), item_name)

        if not os.path.exists(source_full_path):
            return f"⚠️ Source item '{item_name}' not found on the {source_path}."
        
        shutil.move(source_full_path, dest_full_path)
        return f"✅ Successfully moved '{item_name}' from {source_path} to {dest_path}."
    except Exception as e:
        return f"❌ Error moving item: {str(e)}"

def list_directory_contents(path: str) -> str:
    """Lists the contents of a given directory."""
    try:
        full_path = _get_full_path(path)
        if not os.path.isdir(full_path):
            return f"⚠️ '{path}' is not a valid directory."
        
        items = os.listdir(full_path)
        if not items:
            return f"📁 The directory '{path}' is empty."
            
        response = f"📁 Contents of '{path}':\n"
        for item in items[:10]: # List first 10 items
            response += f"- {item}\n"
        if len(items) > 10:
            response += f"...and {len(items) - 10} more."
            
        return response
    except Exception as e:
        return f"❌ Error listing directory: {str(e)}"