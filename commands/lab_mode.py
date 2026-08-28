from services.launcher import start_lab_mode


def run() -> str:
    print("[DEBUG] Lab Mode handler was called.")

    results = start_lab_mode()

    response = [
        "Lab Mode startup results:",
        *[f"- {result}" for result in results],
        "",
        "Lab Mode is ready. What are we building today?",
    ]

    return "\n".join(response)