def main():
    print("A.C.E. online.")
    print("Type 'help' for available commands.")
    print("Type 'exit' to shut down.")

    while True:
        command = input("\nYou > ").strip().lower()

        if command in {"exit", "quit"}:
            print("A.C.E. shutting down.")
            break

        if command == "help":
            print("Available commands:")
            print("- help")
            print("- start lab mode")
            print("- exit")
        elif command == "start lab mode":
            print("Lab Mode command received.")
        else:
            print(f"I do not recognize: {command}")

if __name__ == "__main__":
    main()