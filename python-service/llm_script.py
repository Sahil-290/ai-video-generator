import os
import requests
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL"
)

def generate_with_openai(prompt):
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Provide OPENAI_API_KEY")

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        print("OpenAI generation failed:", e)
        return None


def generate_with_ollama(prompt):
    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )
    response.raise_for_status()
    data = response.json()
    return data.get("response")


def generate_text(prompt):
    provider = os.getenv("LLM_PROVIDER", "ollama").lower()

    if provider == "openai":
        try:
            text = generate_with_openai(prompt)
            if text is not None:
                return text
        except Exception as e:
            print(" OpenAI unavailable, going to ollama", e)

    return generate_with_ollama(prompt)
