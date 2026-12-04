import modules.PYsaves as PYsaves
import modules.PYfiles as PYfiles

class PythonProjectManager:
    def __init__(self):
        self.save_manager = PYsaves.SaveManager()
        self.file_creator = PYfiles.FileCreator()

    def create_project(self, project_name, python_interpreter, file_path):
        """
        Creates a new Python project with the given name.

        Args:
            project_name (str): The name of the new project.

        Returns:
            None

        Side Effects:
            Creates a new directory for the project.
            Creates a new JSON file for the project configuration.
            """

        data = {
            "project_name": project_name,
            "python_interpreter": python_interpreter,
            "file_path": file_path
        }

        self.save_manager.create_empty(f"projects/{project_name}.json", as_dict=False)
        self.save_manager.overwrite(f"projects/{project_name}.json", data)

    def run_project(self, project_name):
        """
        Runs the specified Python project.

        Args:
            project_name (str): The name of the project to run.

        Returns:
            None

        Side Effects:
            Executes the main script of the specified project.
            """
        project_data = self.save_manager.read(f"projects/{project_name}.json")
        if project_data is None:
            print(f"Project '{project_name}' not found.")
            return

        python_interpreter = project_data.get("python_interpreter")
        file_path = project_data.get("file_path")

        if python_interpreter and file_path:
            try:
                import subprocess
                subprocess.run([python_interpreter, file_path])
            except Exception as e:
                print(f"Error running project '{project_name}': {e}")
        else:
            print(f"Invalid configuration for project '{project_name}'.")


    def edit_project(self, project_name, python_interpreter, file_path):
        """
        Edits an existing Python project with the given name.

        Args:
            project_name (str): The name of the project to edit.

        Returns:
            None

        Side Effects:
            Creates a new directory for the project.
            Creates a new JSON file for the project configuration.
            """

        data = {
            "project_name": project_name,
            "python_interpreter": python_interpreter,
            "file_path": file_path
        }
        self.save_manager.overwrite(f"projects/{project_name}.json", data)

    def list_projects(self):
        """
        Lists all available Python projects.

        Returns:
            list: A list of project names.

        Side Effects:
            None
        """
        return self.save_manager.list_files("projects", "*.json")

    def delete_project(self, project_name):
        """
        Deletes the specified Python project.

        Args:
            project_name (str): The name of the project to delete.

        Returns:
            None

        Side Effects:
            Deletes the project directory and configuration file.
            """
        self.save_manager.delete(f"projects/{project_name}.json")