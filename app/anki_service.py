import requests


def upload_card(
    front_content: str,
    back_content: str,
    deck_name: str
):
    r = requests.post('http://127.0.0.1:8765', json={
        "action": "addNote",
        "version": 6,
        "params": {
            "note": {
                "deckName": deck_name,
                "modelName": "Basic",
                "fields": {
                    "Front": front_content,
                    "Back": back_content
                },
            }
        }
    })

    return r.json()


def sync():
    r = requests.post('http://127.0.0.1:8765', json={
        "action": "sync",
        "version": 6,
    })

    return r.json()


def get_deck_names():
    r = requests.post('http://127.0.0.1:8765', json={
        "action": "deckNames",
        "version": 6,
    })

    return r.json()