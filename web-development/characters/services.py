import requests

def get_characters():
    response = requests.get('https://last-airbender-api.fly.dev/api/v1/characters')
    if response.status_code == 200:
        return response.json()
    else:
        return []

get_characters()