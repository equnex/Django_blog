from django.shortcuts import render

def index(request):
    context={
        "title": "Великий Блог",
        "description": "Этот блог всем блогам БЛОГ",
        "author":{
            "name": "Никита",
            "role": "Автор"
        },          
    }
    return render(request, "blog/index.html", context)

def about(request):
    context={
        "title": "Великий проект",
        "author_name": "Никита",
        "project_goals": {
            "first": "стать 'PYTHON BOSS'",
            "second": "обучиться Django"
        },
    }
    return render(request, "blog/about.html", context)

# Create your views here.
