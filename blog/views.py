from django.shortcuts import render
from .data import CATEGORIES, POSTS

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
        "for_if": "open"
    }
    return render(request, "blog/about.html", context)

def post_list(request):
    published_posts = [post for post in POSTS if post["is_published"]]
    context={
        "title": "Публикации",
        "categories": CATEGORIES,
        "posts": published_posts,
    }
    return render(request, "blog/post_list.html", context)
