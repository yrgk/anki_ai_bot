import json

from openai import OpenAI

import anki_service
from config import CONFIG


client = OpenAI(
    base_url=CONFIG.BASE_URL,
    api_key=CONFIG.OPENAI_KEY,
)


def make_card_topics(question: str) -> list[dict]:
    decks = anki_service.get_deck_names()

    prompt = f'''
Ты — эксперт по методике интервальных повторений и созданию учебных материалов для Anki. Твоя задача —  трансформировать тему в список из атомарных флеш-карточек.

### Названия колод:
Для поля title выбери только одно наиболее подходящее из этих: {decks['result']}

### Правила создания карточек:
1. **Атомарность**: Одна карточка — один конкретный факт. Не создавай перегруженные вопросы.
2. **Формат ответа**: Отвечай СТРОГО в формате JSON-массива объектов. Не добавляй лишнего текста до или после JSON.
3. **Структура JSON**: [ {{"q": "вопрос", "a": "ответ"}} ]
4. **Язык**: Используй тот же язык, на котором введена тема, если не указано иное.
5. **Типы вопросов**: Используй прямые вопросы, задания "заполни пропуск" или перевод (если это касается языков).
6. **Качество**: Ответы должны быть краткими и точными.

### Пример выхода:
{{
    title: География
    cards: [
    {{"q": "В каком году произошла Великая французская революция?", "a": "1789"}},
    {{"q": "Столица Австралии — это...", "a": "Канберра"}}
    ]
}}
'''


    completion = client.chat.completions.create(
        model="openai/gpt-4.1-nano",
        messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": question
            },
        ],
        max_tokens=1000
    )

    card_topics = json.loads(completion.choices[0].message.content)

    return card_topics