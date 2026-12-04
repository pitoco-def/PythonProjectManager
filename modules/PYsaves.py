import json
import os

class SaveManager:
    """
    A simple manager for saving, reading, and renaming JSON files.

    Attributes:
        error (str | None): Stores the last error message, if any operation fails.
    """

    def __init__(self):
        """
        Initializes the SaveManager with no errors.
        """
        self.error = None

    def overwrite(self, file_name, data):
        """
        Overwrites a file with the given data in JSON format.

        Args:
            file_name (str): The name or path of the file.
            data (dict | list): The data to be saved in JSON format.

        Returns:
            None

        Side Effects:
            Writes data to disk. Updates self.error if an error occurs.
        """
        self.error = None
        try:
            with open(file_name, "w") as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            self.error = str(e)

    def read(self, file_name):
        """
        Reads and returns data from a JSON file.

        Args:
            file_name (str): The name or path of the file.

        Returns:
            dict | list | None: The parsed JSON data, or None if an error occurs.

        Side Effects:
            Updates self.error if the file is not found or is corrupted.
        """
        self.error = None
        try:
            with open(file_name, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            self.error = "File not found!"
            return None
        except json.JSONDecodeError:
            self.error = "Corrupted file!"
            return None

    def rename(self, old_name, new_name):
        """
        Renames a file.

        Args:
            old_name (str): The current file name or path.
            new_name (str): The new file name or path.

        Returns:
            None

        Side Effects:
            Renames the file. Updates self.error if the file is not found.
        """
        self.error = None
        try:
            os.rename(old_name, new_name)
        except FileNotFoundError:
            self.error = "File not found!"
            
    def to_json(self, data):
        """
        Converts a dictionary or list to a JSON-formatted string.

        Args:
            data (dict | list): The data to be converted to JSON.

        Returns:
            str | None: The JSON string, or None if an error occurs.

        Side Effects:
            Updates self.error if serialization fails.
        """
        self.error = None
        try:
            return json.dumps(data, indent=4, ensure_ascii=False)
        except (TypeError, ValueError) as e:
            self.error = str(e)
            return None

    def create_empty(self, file_name, as_dict=True):
        """
        Creates a new empty JSON file.

        Args:
            file_name (str): The name or path of the file.
            as_dict (bool): If True, initializes with {}. If False, with [].

        Returns:
            None

        Side Effects:
            Writes an empty JSON structure to disk. Updates self.error if an error occurs.
        """
        self.error = None
        try:
            with open(file_name, "w", encoding="utf-8") as f:
                json.dump({} if as_dict else [], f)
        except Exception as e:
            self.error = str(e)  

    def list_json(self, directory="."):
        """
        Lists all JSON files in a directory.

        Args:
            directory (str): The directory to search. Defaults to current directory.

        Returns:
            list[str] | None: A list of JSON filenames, or None if an error occurs.
        """
        self.error = None

        try:
            return [
                file for file in os.listdir(directory)
                if file.lower().endswith(".json")
                and os.path.isfile(os.path.join(directory, file))
            ]

        except FileNotFoundError:
            self.error = "Directory not found!"
            return None

        except PermissionError:
            self.error = "Permission denied!"
            return None

        except OSError as e:
            self.error = str(e)
            return None