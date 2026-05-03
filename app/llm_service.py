import json

from openai import OpenAI

import anki_service
from config import CONFIG


client = OpenAI(
    base_url=CONFIG.BASE_URL,
    api_key=CONFIG.OPENAI_KEY,
)


tools = [
    {
        "type": "function",
        "function": {
            "name": "create_deck",
            "description": "Создать новую колоду",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Название колоды, например, Английский язык"}
                },
                "required": ["title"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_and_upload_cards",
            "description": "Добавить карты в уже существующую колоду",
            "parameters": {
                "type": "object",
                "properties": {
                    "base_topic": {"type": "string", "description": "Общая тема для карточек"},
                    "deck_title": {"type": "string", "description": "Название колоды, куда надо добавить карточки"},
                },
                "required": ["base_topic", "deck_title"]
            }
        }
    },
]


def ask_agent(question: str):
    messages = [
        {"role": "system", "content": "Отвечай кратко и давай отчет по тому, что сделано, не пытайся продолжить диалог."},
        {"role": "user", "content": question},
    ]

    response = client.chat.completions.create(
        model="openai/gpt-4.1-nano",
        messages=messages,
        tools=tools,
        tool_choice='auto',
        max_tokens=1000
    )

    response_message = response.choices[0].message
    tool_calls = response_message.tool_calls
    print(tool_calls)

    if tool_calls:
        messages.append(response_message)

        for tool_call in tool_calls:
            function_name = tool_call.function.name

            if function_name == "create_deck":
                args = json.loads(tool_call.function.arguments)
                result = anki_service.create_deck(args['title'])
                print('result:', result)

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

            elif function_name == "create_and_upload_cards":
                args = json.loads(tool_call.function.arguments)
                result = anki_service.create_and_upload_cards(args['base_topic'], args['deck_title'])
                print(result)

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

        final_response = client.chat.completions.create(
            model="openai/gpt-4.1-nano",
            messages=messages
        )
        return final_response.choices[0].message.content

    return response_message.content


def make_card_topics(base_topic: str, deck_title:str) -> list[dict]:
    deck_titles = anki_service.get_deck_names()
    print(deck_titles)

    prompt = f"""
Твоя задача — извлечь факты из темы и представить их в виде атомарных карточек Anki.

### ПРАВИЛА:
1. **Атомарность**: 1 карточка = 1 минимальный факт. Если концепция сложная, разбей её на несколько вопросов.
2. **Выбор колоды**: В поле "title" запиши наиболее похожее на "{deck_title}" название ТОЛЬКО из предоставленного списка: {deck_titles}.
3. **Типы формулировок**: Используй активное вспоминание (вопросы) и Cloze-удаления (пропуски "...").
4. **Формат**: Выдавай СТРОГО чистый JSON. Без markdown-разметки (без ```json), без вступлений и пояснений.

### СТРУКТУРА ВЫХОДА:
{{
    "title": "выбранное_название_колоды",
    "cards": [
        {{"q": "Вопрос или фраза с ...", "a": "Краткий ответ"}},
        ...
    ]
}}"""

    completion = client.chat.completions.create(
        model="openai/gpt-4.1-nano",
        response_format={ "type": "json_object" },
        messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": f"Тема для карточек: {base_topic}"
            },
        ],
        max_tokens=2000,
    )

    card_topics = json.loads(completion.choices[0].message.content.strip())

    return card_topics