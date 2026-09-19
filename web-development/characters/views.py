from django.shortcuts import render
from asgiref.sync import async_to_sync

from .services import get_characters, translate_characters

def character_list(request):
    characters = get_characters()
    translated_characters = async_to_sync(translate_characters)(characters, 'pt')
    paginated_characters = translated_characters[:10]  

    return render(
        request,
        'characters/character_list.html',
        {'characters': paginated_characters},
    )

# Create your views here.
