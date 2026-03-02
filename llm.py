from openai import OpenAI
from config import LM_STUDIO_URL, MODEL_NAME

client = OpenAI(base_url=LM_STUDIO_URL, api_key="lm-studio")

def ask(user_message: str, search_results: str = None) -> str:
    system = "Ты дружелюбный умный ассистент. Отвечай на русском языке, кратко и понятно."
    
    if search_results:
        system += "\n\nДанные из интернета для ответа:\n" + search_results

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user_message}
        ],
        max_tokens=1024,
        temperature=0.7,
    )
    return response.choices[0].message.content