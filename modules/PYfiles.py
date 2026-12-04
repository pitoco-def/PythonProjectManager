import json
import csv
import os
from pathlib import Path


class FileCreator:
    """
    A manager for creating files and folders in various formats.

    Attributes:
        error (str | None): Stores the last error message, if any operation fails.
    """

    def __init__(self):
        """
        Initializes the FileCreator with no errors.
        """
        self.error = None

    # ─── Pastas ───────────────────────────────────────────────

    def create_folder(self, path):
        """
        Creates a folder (and any missing parent folders).

        Args:
            path (str): The name or path of the folder.

        Returns:
            None

        Side Effects:
            Creates the folder on disk. Updates self.error if an error occurs.
        """
        self.error = None
        try:
            Path(path).mkdir(parents=True, exist_ok=True)
        except Exception as e:
            self.error = str(e)

    def delete_folder(self, path):
        """
        Deletes a folder and everything inside it.

        Args:
            path (str): The name or path of the folder.

        Returns:
            None

        Side Effects:
            Deletes the folder recursively. Updates self.error if not found.
        """
        self.error = None
        try:
            import shutil
            shutil.rmtree(path)
        except FileNotFoundError:
            self.error = "Folder not found!"
        except Exception as e:
            self.error = str(e)

    # ─── Arquivos ─────────────────────────────────────────────

    def create_empty(self, file_name, fmt="json"):
        """
        Creates a new empty file in the specified format.

        Args:
            file_name (str): The name or path of the file.
            fmt (str): The format — "json", "csv", "txt", "md", "xml", "yaml".

        Returns:
            None

        Side Effects:
            Writes an empty file to disk. Updates self.error if an error occurs.
        """
        self.error = None
        try:
            Path(file_name).parent.mkdir(parents=True, exist_ok=True)
            with open(file_name, "w", encoding="utf-8") as f:
                if fmt == "json":
                    f.write("{}")
                elif fmt == "csv":
                    pass  # vazio
                elif fmt == "xml":
                    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<root/>')
                elif fmt == "yaml":
                    f.write("# Empty YAML file\n")
                else:  # txt, md, etc.
                    pass
        except Exception as e:
            self.error = str(e)

    def create_json(self, file_name, data):
        """
        Creates a JSON file with the given data.

        Args:
            file_name (str): The name or path of the file.
            data (dict | list): The data to be saved.

        Returns:
            None

        Side Effects:
            Writes JSON to disk. Updates self.error if an error occurs.
        """
        self.error = None
        try:
            Path(file_name).parent.mkdir(parents=True, exist_ok=True)
            with open(file_name, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            self.error = str(e)

    def create_csv(self, file_name, data, header=None):
        """
        Creates a CSV file with the given data.

        Args:
            file_name (str): The name or path of the file.
            data (list[list]): Rows of data, e.g. [["João", 30], ["Maria", 25]].
            header (list[str] | None): Column names. If None, uses first row.

        Returns:
            None

        Side Effects:
            Writes CSV to disk. Updates self.error if an error occurs.
        """
        self.error = None
        try:
            Path(file_name).parent.mkdir(parents=True, exist_ok=True)
            with open(file_name, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                if header:
                    writer.writerow(header)
                writer.writerows(data)
        except Exception as e:
            self.error = str(e)

    def create_txt(self, file_name, content=""):
        """
        Creates a plain text file with the given content.

        Args:
            file_name (str): The name or path of the file.
            content (str): The text to write.

        Returns:
            None

        Side Effects:
            Writes text to disk. Updates self.error if an error occurs.
        """
        self.error = None
        try:
            Path(file_name).parent.mkdir(parents=True, exist_ok=True)
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(content)
        except Exception as e:
            self.error = str(e)

    def create_yaml(self, file_name, data):
        """
        Creates a YAML file with the given data.

        Args:
            file_name (str): The name or path of the file.
            data (dict): The data to be saved.

        Returns:
            None

        Side Effects:
            Writes YAML to disk. Updates self.error if an error occurs.
            Requires the 'pyyaml' package (pip install pyyaml).
        """
        self.error = None
        try:
            import yaml
            Path(file_name).parent.mkdir(parents=True, exist_ok=True)
            with open(file_name, "w", encoding="utf-8") as f:
                yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
        except ImportError:
            self.error = "pyyaml not installed. Run: pip install pyyaml"
        except Exception as e:
            self.error = str(e)

    # ─── Utilitários ──────────────────────────────────────────

    def exists(self, path):
        """
        Checks if a file or folder exists.

        Args:
            path (str): The name or path to check.

        Returns:
            bool: True if the path exists, False otherwise.
        """
        return Path(path).exists()

    def list_folder(self, path="."):
        """
        Lists all files and folders inside a directory.

        Args:
            path (str): The directory to list. Defaults to current folder.

        Returns:
            list[str] | None: Names of files/folders, or None on error.
        """
        self.error = None
        try:
            return [p.name for p in Path(path).iterdir()]
        except Exception as e:
            self.error = str(e)
            return None   