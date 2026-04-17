from django.http import JsonResponse
from collections import defaultdict
from django.views.decorators.csrf import csrf_exempt
from .models import Prompt

import json

view_store = defaultdict(int)

def get_prompts(request):
    if request.method == "GET":
        prompts = list(Prompt.objects.all().values())
        return JsonResponse(prompts, safe=False)


@csrf_exempt
def create_prompt(request):
    if request.method == "POST":
        data = json.loads(request.body)

        prompt = Prompt.objects.create(
            title=data.get("title"),
            content=data.get("content"),
            complexity=data.get("complexity")
        )

        return JsonResponse({
            "id": prompt.id,
            "message": "Prompt created successfully"
        })


def get_prompt(request, id):
    try:
        prompt = Prompt.objects.get(id=id)

       
        view_store[id] += 1

        return JsonResponse({
            "id": prompt.id,
            "title": prompt.title,
            "content": prompt.content,
            "complexity": prompt.complexity,
            "created_at": str(prompt.created_at),
            "view_count": view_store[id]
        })

    except Prompt.DoesNotExist:
        return JsonResponse({"error": "Prompt not found"}, status=404)