from commands import help, lab_mode


COMMANDS = {
    "help": help.run,
    "start lab mode": lab_mode.run,
}


def handle(command_text: str) -> str:
    command = command_text.strip().lower()

    if command in COMMANDS:
        return COMMANDS[command]()

    return (
        f"I do not recognize: '{command}'.\n"
        "Type 'help' to view supported commands."
    )