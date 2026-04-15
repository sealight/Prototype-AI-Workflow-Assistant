import json
from openai import OpenAI

#specifying agent
client = OpenAI(timeout=30)

#specifying agent model
MODEL_NAME = "gpt-4.1-mini"

#our function to prompt the agent, supplying prompt
def call_model(prompt: str) -> str:
    try:
        response = client.responses.create(
            model=MODEL_NAME,
            input=prompt,
        )
        return response.output_text.strip()
    except Exception as exc:
        raise RuntimeError(f"OpenAI API call failed: {exc}") from exc