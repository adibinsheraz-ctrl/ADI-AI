import requests
import os
import json


def get_ai_response(message: str, history: list = []):
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/adi-assistant", # Required by OpenRouter
        "X-Title": "ADI Assistant"
    }
    
    # Prepare messages
    messages = [
        {"role": "system", "content": "You are ADI, a helpful AI assistant. If the user asks a question that requires current real-world information (news, weather, facts after 2021), reply ONLY with 'SEARCH: <query>' to perform a web search. Example: 'SEARCH: current weather in Tokyo'. Otherwise, answer directly."}
    ]
    messages.extend(history)
    messages.append({"role": "user", "content": message})

    data = {
        "model": "anthropic/claude-3-haiku", # Or "anthropic/claude-3-haiku" for speed
        "messages": messages
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        result = response.json()
        return result['choices'][0]['message']['content']
    except Exception as e:
        print(f"Error calling OpenRouter: {e}")
        return "I'm having trouble connecting to my brain right now."
