# from pathlib import Path
#
#
# def scan_directory(directory: Path) -> list[Path]:
#     if not directory.exists():
#         raise FileNotFoundError(
#             f"Directory not found :{directory}"
#         )
#     if not directory.is_dir():
#         raise NotADirectoryError(
#
#             f"Path not found :{directory}"
#         )
#     files = [
#         path
#         for path in directory.rglob("*")
#         if path.is_file()
#         and not path.name.startswith("~$")

#     ]
#     return sorted(files)

from pathlib import Path
import os


def scan_directory(directory: Path) -> list[Path]:

    if not directory.exists():
        raise FileNotFoundError(
            f"Directory not found: {directory}"
        )

    if not directory.is_dir():
        raise NotADirectoryError(
            f"Path is not a directory: {directory}"
        )

    files = []

    for path in directory.rglob("*"):

        if not path.is_file():
            continue

        # Ignore Office temporary files
        if path.name.startswith("~$"):
            continue

        # Ignore hidden files on Windows
        if os.name == "nt":
            attributes = path.stat().st_file_attributes

            if attributes & 0x02:
                continue

        # Ignore hidden files on Linux
        elif path.name.startswith("."):
            continue

        files.append(path)

    return sorted(files)
