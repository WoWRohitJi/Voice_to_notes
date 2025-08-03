import requests
from config import Config


def rewrite_text_with_azure(text: str) -> str:
    url = f"{Config.AZURE_OPENAI_ENDPOINT}openai/deployments/{Config.AZURE_OPENAI_DEPLOYMENT}/chat/completions?api-version={Config.AZURE_OPENAI_API_VERSION}"

    headers = {
        "Content-Type": "application/json",
        "api-key": Config.AZURE_OPENAI_API_KEY
    }

    body = {
        "messages": [
            {"role": "system", "content": "Convert this rough transcript into well-organized, clean notes."},
            {"role": "user", "content": text}
        ],
        "temperature": 0.7,
        "top_p": 1,
        "frequency_penalty": 0,
        "presence_penalty": 0,
        "max_tokens": 800,
    }

    response = requests.post(url, headers=headers, json=body)
    response.raise_for_status()

    return response.json()['choices'][0]['message']['content']
