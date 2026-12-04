import os
import modules.PYsaves as PYsaves
import modules.PYfiles as PYfiles
from tkinter import Tk, filedialog
from ppm import PythonProjectManager
import sys

ppm = PythonProjectManager()
files = PYfiles.FileCreator()
saves = PYsaves.SaveManager()
root = Tk()
root.withdraw()

def quit_command():
    print("Exiting Python Project Manager...")
    raise SystemExit

def clear_command():
    os.system('cls' if os.name == 'nt' else 'clear')      

def enable_file_explorer_command():
    if saves.read("data/config/fileexplorerenebled.json").get("fileExplorerEnabled") == "True":
        print("File Explorer is already enabled.")
    else:
        saves.overwrite("data/config/fileexplorerenebled.json", {"fileExplorerEnabled": "True"})

def disable_file_explorer_command():
    if saves.read("data/config/fileexplorerenebled.json").get("fileExplorerEnabled") == "False":
        print("File Explorer is already disabled.")
    else:
        saves.overwrite("data/config/fileexplorerenebled.json", {"fileExplorerEnabled": "False"})

def create_project_command():

    if saves.read("data/config/fileexplorerenebled.json").get("fileExplorerEnabled") == "False":
        name = input("Enter the project name: ")
        python_interpreter = input("Enter the path to the Python interpreter or leave blank to use the default: ")
        file_path = input("Enter the path to the main Python file: ")

    elif saves.read("data/config/fileexplorerenebled.json").get("fileExplorerEnabled") == "True":
        name = input("Enter the project name: ")
        print("Please select the Python interpreter and the main Python file using the file explorer.")
        python_interpreter = filedialog.askopenfilename(title="Select Python Interpreter or leave blank to use the default", filetypes=[("Python Files", "*.py")])
        file_path = filedialog.askopenfilename(title="Select Main Python File", filetypes=[("Python Files", "*.py")])

    if not python_interpreter:
        python_interpreter = sys.executable  # Use default interpreter if none provided

    ppm.create_project(name, python_interpreter, file_path)
    print(f"Project '{name}' created successfully.")

def run_project_command():
    project_name = input("Enter the project name to run: ")
    ppm.run_project(project_name)

def reset_command():
    confirmation = input("Are you sure you want to reset the project manager? This will delete all projects. (yes/no): ")
    if confirmation.lower() == 'yes':
        files.delete_folder("projects")
        files.create_folder("projects")
    else:
        print("Reset operation cancelled.")

def help_command():
    print(f"{'Categoria':<22} {'Comando':<20}")
    print("-" * 42)

    for category, category_commands in commands_list.items():
        for name in category_commands:
            print(f"{category:<22} {name:<20}")

def edit_project_command():


    project_name = input("Enter the project name to edit: ")
    interpreter = input("Enter the new path to the Python interpreter (leave blank to keep current): ")
    file_path = input("Enter the new path to the main Python file (leave blank to keep current): ")

    ppm.edit_project(project_name, interpreter if interpreter else saves.read(f"projects/{project_name}.json").get("python_interpreter"), file_path if file_path else saves.read(f"projects/{project_name}.json").get("file_path"))

def list_projects_command():
    projects = ppm.list_projects()
    if not projects:
        print("No projects found.")
    else:
        print("Projects:")
        for project in projects:
            print(f"- {project}")

commands_list = {
    "config_commands": {
        "quit": quit_command,
        "reset": reset_command,
        "clear": clear_command,
    },
    "normal_commands": {
        "create_project": create_project_command,
        "run_project": run_project_command,
        "help": help_command,
        "edit_project": edit_project_command,
        "list_projects": list_projects_command,
        "enable_file_explorer": enable_file_explorer_command,
        "disable_file_explorer": disable_file_explorer_command,},
    "extension_commands": {},
}

# Carrega as extensões depois que commands_list já existe.
from data.extensions_loader import load_extensions

loaded_extensions, extension_errors = load_extensions(commands_list)

for extension_name in loaded_extensions:
    print(f"[EXTENSION] Loaded: {extension_name}")

for extension_name, error in extension_errors:
    print(f"[EXTENSION ERROR] {extension_name}: {error}")
