from core.logger import log
from core.router import handle


def main():
    print("A.C.E. online.")
    print("Type 'help' for available commands.")
    print("Type 'exit' to shut down.")

    while True:
        command = input("\nYou > ").strip()

        if command.lower() in {"exit", "quit"}:
            print("A.C.E. shutting down.")
            break

        response = handle(command)
        log(command, response)
        print(f"\nA.C.E. > {response}")


if __name__ == "__main__":
    main()