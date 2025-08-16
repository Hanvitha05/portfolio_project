from django.shortcuts import render
from django.http import JsonResponse

KB = {
    "skills": "Python, Django, HTML, CSS, JavaScript.",
    "education": "Bachelor in Computer Science.",
    "projects": "Portfolio Website, Restaurant App.",
    "contact": "You can email me at your@email.com."
}

def ask_ai_page(request):
    return render(request, "askai_pro/chat.html")

def ask_ai_api(request):
    q = request.GET.get("q", "").lower()
    for key, val in KB.items():
        if key in q:
            return JsonResponse({"answer": val})
    return JsonResponse({"answer": "Sorry, I don't have info about that."})
