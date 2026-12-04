from pathlib import Path
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
import re
import sys


def get_extensions_dir():
    """
    Em execução normal: pasta 'extensions' ao lado de main.py.
    Em um executável PyInstaller: pasta 'extensions' ao lado do .exe.
    """
    if getattr(sys, "frozen", False):
        application_dir = Path(sys.executable).resolve().parent
    else:
        application_dir = Path(__file__).resolve().parent.parent

    return application_dir / "extensions"


EXTENSIONS_DIR = get_extensions_dir()


def load_extensions(commands_list):
    EXTENSIONS_DIR.mkdir(parents=True, exist_ok=True)

    loaded = []
    errors = []

    core_commands = (
        set(commands_list.get("config_commands", {}))
        | set(commands_list.get("normal_commands", {}))
    )
    registered_extension_commands = commands_list["extension_commands"]

    for file in sorted(EXTENSIONS_DIR.glob("*.ppmextension")):
        module_name = f"ppm_extension_{file.stem}"

        try:
            # Carrega o arquivo .ppmextension como código-fonte Python.
            loader = SourceFileLoader(module_name, str(file))
            spec = spec_from_loader(module_name, loader)

            if spec is None:
                raise ImportError("Não foi possível criar o módulo.")

            module = module_from_spec(spec)
            sys.modules[module_name] = module
            loader.exec_module(module)

            register = getattr(module, "register", None)
            if not callable(register):
                raise ValueError(
                    "A extensão precisa declarar register(commands)."
                )

            # A extensão registra primeiro em um dicionário temporário.
            # Assim, um erro não deixa comandos parcialmente registrados.
            pending_commands = {}
            register(pending_commands)

            if not pending_commands:
                raise ValueError("A extensão não registrou nenhum comando.")

            for command_name, callback in pending_commands.items():
                if not isinstance(command_name, str) or not command_name.strip():
                    raise ValueError("Nome de comando inválido.")
                if not re.fullmatch(r"[a-zA-Z0-9_-]+", command_name):
                    raise ValueError(
                        f"Nome de comando inválido: {command_name!r}. "
                        "Use letras, números, '_' ou '-'."
                    )
                if not callable(callback):
                    raise ValueError(
                        f"O comando {command_name!r} não aponta para uma função."
                    )
                if command_name in core_commands:
                    raise ValueError(
                        f"O comando {command_name!r} já pertence ao PPM."
                    )
                if command_name in registered_extension_commands:
                    raise ValueError(
                        f"O comando {command_name!r} já foi registrado "
                        "por outra extensão."
                    )

            registered_extension_commands.update(pending_commands)
            loaded.append(file.name)

        except Exception as error:
            sys.modules.pop(module_name, None)
            errors.append((file.name, str(error)))

    return loaded, errors
