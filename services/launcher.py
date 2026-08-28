import os
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
LAB_NOTES = PROJECT_ROOT / "data" / "lab-notes.md"


def open_in_vscode(path: Path) -> str:
    try:
        subprocess.Popen(["code", str(path)])
        return f"Opened VS Code workspace: {path.name}"
    except FileNotFoundError:
        return "Could not find the 'code' command. Open the project in VS Code manually."


def open_file(path: Path) -> str:
    try:
        path.touch(exist_ok=True)
        os.startfile(path)
        return f"Opened file: {path.name}"
    except OSError as error:
        return f"Could not open {path.name}: {error}"


def open_spotify() -> str:
    try:
        os.startfile("spotify:")
        return "Opened Spotify desktop app."
    except OSError as error:
        return f"Could not open Spotify desktop app: {error}"


def start_lab_mode() -> list[str]:
    return [
        open_in_vscode(PROJECT_ROOT),
        open_file(LAB_NOTES),
        open_spotify(),
    ]