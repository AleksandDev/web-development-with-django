from django.shortcuts import render
from django.http import JsonResponse
from .services import get_characters

def character_list(request):
    characters = get_characters()

    return JsonResponse({"characters": characters}, safe=False)

# Create your views here.
