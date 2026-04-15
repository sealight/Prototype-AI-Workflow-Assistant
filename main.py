from workflows import summarize_text, classify_text, extract_fields, draft_response
from utils import save_result

#creates a dictionary 
WORKFLOW_MAP = {
    "1": ("summarize", summarize_text),
    "2": ("classify", classify_text),
    "3": ("extract", extract_fields),
    "4": ("draft", draft_response),
}


def get_choice() -> str:
    print("AI Workflow Assistant")
    print("---------------------")
    print("1. Summarize text")
    print("2. Classify message")
    print("3. Extract fields")
    print("4. Draft response")

    choice = input("\nChoose a workflow (1-4): ").strip()
    if choice not in WORKFLOW_MAP:
        raise ValueError("Invalid choice. Please enter 1, 2, 3, or 4.")
    return choice


def get_user_input() -> str:
    print(
        "\nPaste your text below. Press Enter, then Ctrl+D (Mac/Linux) "
        "or Ctrl+Z then Enter (Windows) when done:\n"
    )

    lines = []
    try:
        while True:
            lines.append(input())
    except EOFError:
        pass

    return "\n".join(lines).strip()


def main():
    try:
        choice = get_choice()
        workflow_name, workflow_func = WORKFLOW_MAP[choice]

        text = get_user_input()
        if not text:
            print("No input provided.")
            return

        print(f"\nRunning workflow: {workflow_name}")
        result = workflow_func(text)

        print("\nResult:\n")
        print(result)

        saved_path = save_result(workflow_name, text, result)
        print(f"\nSaved to: {saved_path}")

    except Exception as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()