#coding:utf-8
from django.shortcuts import render
from django.http import Http404, HttpResponseRedirect
from django.core.urlresolvers import reverse
from articles.models import Article
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect

def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})

def get_article(request, article_id):
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {"post": post})
    except Article.DoesNotExist:
        raise Http404

def create_post(request):
    if request.method == "POST":
        form = {
            'text': request.POST["text"],
            'title': request.POST["title"]
        }
        if form["text"] and form["title"]:
            article = Article.objects.create(
                text=form["text"],
                title=form["title"],
                author=request.user
            )
            return HttpResponseRedirect(reverse('get_article', args=[article.id]))
        else:
            form['errors'] = u"Не все поля заполнены"
            return render(request, 'create_post.html', {'form': form})
    else:
        return render(request, 'create_post.html', {})
def register(request):
    if request.method == "POST":
        form = {
            'username': request.POST['username'],
            'email': request.POST['email'],
            'password': request.POST['password'],
            'password2': request.POST['password2']
        }
        
        if form['password'] != form['password2']:
            form['errors'] = u"Пароли не совпадают"
            return render(request, 'register.html', {'form': form})
        
        try:
            User.objects.get(username=form['username'])
            form['errors'] = u"Пользователь с таким именем уже существует"
            return render(request, 'register.html', {'form': form})
        except User.DoesNotExist:
            pass
        
        if form['username'] and form['email'] and form['password']:
            user = User.objects.create_user(
                username=form['username'],
                email=form['email'],
                password=form['password']
            )
            user = authenticate(username=form['username'], password=form['password'])
            login(request, user)
            return HttpResponseRedirect('/')
        else:
            form['errors'] = u"Заполните все поля"
            return render(request, 'register.html', {'form': form})
    else:
        return render(request, 'register.html', {})

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return HttpResponseRedirect('/')
        else:
            return render(request, 'login.html', {'errors': u"Неверный логин или пароль"})
    else:
        return render(request, 'login.html', {})

def logout_view(request):
    logout(request)
    return HttpResponseRedirect('/')