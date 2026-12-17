import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import os
    import requests

    return os, requests


@app.cell
def _(os, requests):
    api_key = os.environ.get("OPENAI_API_KEY")
    invoke_url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json",
    }

    payload = {
      "model": "gpt-6.2-sol",
      "messages": [
        {
          "role": "user",
          "content": "Say \"BANGKOK\" backward."
        }
      ]
    }

    response = requests.post(invoke_url, headers=headers, json=payload)
    print(response.json())


if __name__ == "__main__":
    app.run()
