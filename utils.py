import json
from datetime import datetime
from pathlib import Path


OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)


def save_result(workflow_name: str, input_text: str, output_data) -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = OUTPUT_DIR / f"{workflow_name}_{timestamp}.json"

    payload = {
        "workflow": workflow_name,
        "timestamp": timestamp,
        "input": input_text,
        "output": output_data,
    }

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    return str(file_path)