from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Category, Post, Comment
from .forms import UserRegisterForm, UserUpdateForm, CategoryForm, PostForm, CommentForm

# --- Главная страница (Список категорий) ---
def home(request):
    categories = Category.objects.all()
    return render(request, 'forum/index.html', {'categories': categories})

# --- Регистрация ---
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Сразу логин после регистрации
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'forum/register.html', {'form': form})

# --- Создание категории ---
@login_required # Только для авторизованных
def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES) # request.FILES для картинок
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'forum/category_form.html', {'form': form})

# --- Профиль ---
@login_required
def profile(request):
    if request.method == 'POST':
        # Передаем POST данные, файлы (картинку) и указываем, кого обновляем (instance)
        u_form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        if u_form.is_valid():
            u_form.save()
            return redirect('profile') # Перезагружаем страницу
    else:
        # Если GET запрос, просто заполняем форму текущими данными
        u_form = UserUpdateForm(instance=request.user)

    context = {
        'u_form': u_form
    }
    return render(request, 'forum/profile.html', context)

# --- Категории ---

def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    # Получаем все посты этой категории, отсортированные по дате (свежие сверху)
    posts = category.posts.all().order_by('-created_at')
    return render(request, 'forum/category_detail.html', {'category': category, 'posts': posts})

@login_required
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    # Проверка прав: только суперюзер
    if request.user.is_superuser:
        category.delete()
        messages.success(request, 'Категория успешно удалена.')
        return redirect('home')
    else:
        messages.error(request, 'У вас нет прав для удаления категории.')
        return redirect('category_detail', pk=pk)

# --- Посты ---

@login_required
def create_post(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.category = category
            post.save()
            return redirect('category_detail', pk=pk)
    else:
        form = PostForm()
    return render(request, 'forum/post_form.html', {'form': form, 'category': category})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all().order_by('created_at')
    
    # Обработка формы комментария здесь же
    if request.method == 'POST' and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.post = post
            comment.save()
            return redirect('post_detail', pk=pk) # Перезагрузка страницы
    else:
        form = CommentForm()

    context = {
        'post': post,
        'comments': comments,
        'form': form
    }
    return render(request, 'forum/post_detail.html', context)

@login_required
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # Удаление: автор или админ
    if request.user == post.author or request.user.is_superuser:
        category_id = post.category.id
        post.delete()
        messages.success(request, 'Пост удален.')
        return redirect('category_detail', pk=category_id)
    else:
        messages.error(request, 'Вы не можете удалить этот пост.')
        return redirect('post_detail', pk=pk)

# --- Комментарии ---

@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    post_pk = comment.post.pk
    # Удаление: автор комментария или админ
    if request.user == comment.author or request.user.is_superuser:
        comment.delete()
        messages.success(request, 'Комментарий удален.')
    else:
        messages.error(request, 'Вы не можете удалить этот комментарий.')
    return redirect('post_detail', pk=post_pk)

# --- Лайки ---

@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    # Проверяем, есть ли уже лайк
    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
        
    # потом можно сделать AJAX, чтобы страница не моргала
    return redirect('post_detail', pk=pk)

@login_required
def like_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    
    if comment.likes.filter(id=request.user.id).exists():
        comment.likes.remove(request.user)
    else:
        comment.likes.add(request.user)
        
    # Возвращаемся на страницу поста, к которому относится комментарий
    return redirect('post_detail', pk=comment.post.pk)