from django.shortcuts import render
from .services import get_characters

def character_list(request):
    characters = get_characters()

    return render(request, 'characters/character_list.html', {'characters': characters})

# Create your views here.
