import requests

import llm_service
from config import CONFIG


def _anki_request(payload: dict):
    return requests.post(CONFIG.ANKI_CONNECT_URL, json=payload)


def upload_card(
    front_content: str,
    back_content: str,
    deck_name: str
):
    r = _anki_request({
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
    r = _anki_request({
        "action": "sync",
        "version": 6,
    })

    return r.json()


def create_and_upload_cards(base_topic: str, deck_title:str):
    card_topics = llm_service.make_card_topics(base_topic, deck_title)

    deck_title = card_topics['title']
    cards = card_topics['cards']

    skipped = 0
    existed_cards = get_card_names(deck_title)

    for card in cards:
        if card['q'] in existed_cards:
            skipped += 1
            continue

        response = upload_card(card['q'], card['a'], deck_title)
        if response['error'] != None:
            raise Exception(f'Произошла ошибка с созданием карты! error: {response['error']}')

    sync()

    return f'ok, {len(cards)-skipped} cards added to {deck_title} deck'


def get_deck_names():
    r = _anki_request({
        "action": "deckNames",
        "version": 6,
    })

    return r.json()['result']


def get_card_names(deck_title: str):
    r = _anki_request({
        "action": "findCards",
        "version": 6,
        "params": {
        "query": f"deck:{deck_title}"
    }
    })

    card_ids = r.json()['result']
    r = _anki_request({
        "action": "cardsInfo",
        "version": 6,
        "params": {
        "cards": card_ids
    }
    })

    card_questions = [x['fields']['Front']['value'] for x in r.json()['result']]

    return card_questions



def create_deck(title: str):
    r = _anki_request({
        "action": "createDeck",
        "version": 6,
        "params": {
            "deck": title,
        }
    })

    sync()

    if r.json()['error'] == None:
        return 'ok'
    else:
        return r.json()['error']