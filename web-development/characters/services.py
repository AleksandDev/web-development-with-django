import requests
from googletrans import Translator

def get_characters():
    response = requests.get('https://last-airbender-api.fly.dev/api/v1/characters')
    if response.status_code == 200:
        return response.json()
    else:
        return []

async def translate_value(translator, value, target_language):
    if isinstance(value, list):
        return [
            await translate_value(translator, item, target_language)
            for item in value
            if item
        ]

    result = await translator.translate(
        value,
        src="en",
        dest=target_language
    )
    return result.text

async def translate_characters(characters, target_language):
    translated_characters = []

    async with Translator() as translator:
        for character in characters:
            translated_character = character.copy()
            for field in ('name', 'affiliation', 'enemies'):
                value = character.get(field)
                if value:
                    translated_character[field] = await translate_value(
                        translator,
                        value,
                        target_language
                    )

            translated_characters.append(translated_character)

    return translated_characters
