import os

def get_folder_size(filepath, follow_symlinks=False):
    """
    Calculates the total size of a given directory (including all subdirectories and files).

    Args:
        filepath (str): The path to the directory.
        follow_symlinks (bool): If True, symbolic links will be followed.
                                 Defaults to False.

    Returns:
        int: The total size of the directory in bytes.
    """
    total_size = 0
    if not os.path.exists(filepath):
        print(f"Error: Path '{filepath}' does not exist.")
        return 0
    if os.path.isfile(filepath):
        return os.path.getsize(filepath)

    for dirpath, dirnames, filenames in os.walk(filepath, followlinks=follow_symlinks):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            # Skip if it is a symbolic link that points to a non-existent file
            # or if follow_symlinks is False and it's a symlink.
            if not os.path.islink(fp) or follow_symlinks:
                try:
                    total_size += os.path.getsize(fp)
                except FileNotFoundError:
                    # This can happen if a file is deleted during the walk
                    print(f"Warning: File not found during size calculation: {fp}")
                except PermissionError:
                    print(f"Warning: Permission denied to access file: {fp}")
    return total_size

def convert_bytes_to_human_readable(size_bytes):
    """
    Converts a size in bytes to a human-readable format (e.g., KB, MB, GB).

    Args:
        size_bytes (int): The size in bytes.

    Returns:
        str: The human-readable size string.
    """
    if size_bytes == 0:
        return "0 Bytes"
    
    # Define units and their corresponding powers of 1024
    units = ["Bytes", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB"]
    
    # Calculate the appropriate unit index
    i = 0
    while size_bytes >= 1024 and i < len(units) - 1:
        size_bytes /= 1024
        i += 1
    
    return f"{size_bytes:.2f} {units[i]}"

def main():
    """
    Main function to get the directory path from the user and display folder sizes.
    """
    # Replace this with the actual path you want to analyze
    # For example: base_path = r"C:\Users\YourUser\Documents\MyProject"
    base_path = r"E:\New folder (2)\twitter_media_harvest\JadeBabii" # User's specified path

    if not os.path.isdir(base_path):
        print(f"Error: The specified path '{base_path}' is not a valid directory.")
        return

    print(f"Analyzing folder sizes in: {base_path}\n")

    # Get all immediate entries in the base directory
    try:
        entries = os.listdir(base_path)
    except PermissionError:
        print(f"Error: Permission denied to access directory: {base_path}")
        return
    except OSError as e:
        print(f"Error accessing directory '{base_path}': {e}")
        return

    folder_sizes = {}

    for entry_name in entries:
        full_path = os.path.join(base_path, entry_name)
        if os.path.isdir(full_path):
            print(f"Calculating size for: {entry_name}...")
            size = get_folder_size(full_path)
            folder_sizes[entry_name] = size
        # Optionally, you can also calculate size for files directly in the base_path
        # elif os.path.isfile(full_path):
        #     try:
        #         size = os.path.getsize(full_path)
        #         folder_sizes[entry_name] = size
        #     except FileNotFoundError:
        #         print(f"Warning: File not found: {full_path}")
        #     except PermissionError:
        #         print(f"Warning: Permission denied to access file: {full_path}")


    if not folder_sizes:
        print("No subfolders found or no sizes could be calculated.")
        return

    print("\n--- Folder Sizes ---")
    # Sort folders by size in descending order
    sorted_folders = sorted(folder_sizes.items(), key=lambda item: item[1], reverse=True)

    for folder, size in sorted_folders:
        human_readable_size = convert_bytes_to_human_readable(size)
        print(f"{folder}: {human_readable_size}")

if __name__ == "__main__":
    main()