import json
from django.http import JsonResponse
from chatbot.rag.pipeline import ask
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

def index(request):
    return render(request, 'index.html')

@csrf_exempt
def chatbot_api(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        question = data.get('question')
        response = ask(question)

        return JsonResponse({'mensaje': response})

    return JsonResponse({'error': 'Solo se permiten peticiones POST'})
