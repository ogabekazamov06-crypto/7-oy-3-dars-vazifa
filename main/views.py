from multiprocessing import context

from django.db.models import Model
from django.http import HttpRequest
from django.shortcuts import render, redirect
from .forms import CategoryForm
from django.contrib.auth.decorators import login_required

from .models import Category, News, Comment
from .forms import NewsForm,CommentForm


def home(request):
    categories = Category.objects.all()
    news = News.objects.all()

    context = {
        'categories': categories,
        'news': news,
        'title': "Yangiliklar"
    }
    return render(request, 'main/index.html', context)




def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = CategoryForm()

    return render(request, 'main/category_add.html', {
        'form': form
    })


def news_detail(request, news_id):
    news = News.objects.get(id=news_id)


    categories = Category.objects.all()
    comments = Comment.objects.filter(news =news)

    news.views += 1
    news.save()

    context = {
        'news': news,
        'categories': categories,
        'form':CommentForm()
    }
    return render(request, 'main/detail.html', context)


def news_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(id=category_id)

    news = News.objects.filter(category=category)

    context = {
        'categories': categories,
        'news': news,
        'title': category.name
    }
    return render(request, 'main/index.html', context)


def add_news(request: HttpRequest):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = NewsForm(request.POST, request.FILES)
            if form.is_valid():
                news = form.save()
                return redirect('detail', news_id=news.pk)
        else:
            form = NewsForm()
        context = {
            'form': form
        }
        return render(request, 'main/news_add.html', context)
    else:
        return redirect('home')


def update_news(request, news_id: int):
    new = News.objects.get(pk=news_id)
    if request.method == 'POST':
        form = NewsForm(data=request.POST, files=request.FILES, instance=new)
        if form.is_valid:
            form.save()
            return redirect('detail', news_id=new.id)

    form = NewsForm(instance=new)
    context = {
        'form': form
    }

    return render(request, 'main/news_add.html', context)


def delete_news(request, news_id):
    new = News.objects.get(pk=news_id)

    if request.method == 'POST':
        new.delete()
        return redirect('home')

    context = {
        'new': new
    }

    return render(request, 'main/confirm_delete.html', context)




@login_required(login_url='home')
def save_comment(request, news_id: int):
    new = News.objects.get(id= news_id)
    if request.method == "POST":
        form = CommentForm(data=request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.new = new
            comment.user = request.user
            comment.save()
    return redirect('detail',new_id = news_id)


@login_required(login_url='home')
def update_comment(requets,news_id: int, comment_id: int):
    comment = Comment.objects.get(id=comment_id, news_id=news_id)
    context = {
        'form': CommentForm(instance=comment)
    }
    return  redirect(requets,'main/update_comment.html', context)



@login_required(login_url='home')
def delete_comment(request, comment_id: int):
    comment = Comment.objects.get(pk=comment_id)
    if comment.user == request.user or request.user.is_superuser:
        if request.method == 'POST':
            news_id = comment.new.pk
            comment.delete()
            return redirect('detail', news_id=news_id)
        return render(request, 'main/confirm_delete_comment.html', {'comment': comment})
    else: return redirect('home')
