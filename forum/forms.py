from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Category, Post, Comment

# 1. Registration
class UserRegisterForm(UserCreationForm):
    birth_date = forms.DateField(
        label="Дата рождения", 
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )
    email = forms.EmailField(
        label="Email", 
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = CustomUser
        # registration fields
        fields = ['username', 'first_name', 'last_name', 'email', 'birth_date']
        
    # Add boostrap automatically
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if 'class' not in self.fields[field].widget.attrs:
                self.fields[field].widget.attrs['class'] = 'form-control'

# 2. Profile Update Form
class UserUpdateForm(forms.ModelForm):
    birth_date = forms.DateField(
        label="Дата рождения",
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )

    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email', 'birth_date', 'avatar']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = 'form-control'

# 3. Category Creation
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['title', 'description', 'icon']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'icon': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Название категории',
            'description': 'Описание',
            'icon': 'Иконка (необязательно)'
        }

# 4. Post Creation
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }
        labels = {
            'title': 'Заголовок темы',
            'text': 'Содержание'
        }

# 5. Comment Creation
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Напишите комментарий...'}),
        }
        labels = {
            'text': ''
        }