import re
from datetime import date
from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.Form):
    username = forms.CharField(label='Логин', max_length=150)
    full_name = forms.CharField(label='ФИО', max_length=200)
    birth_date = forms.DateField(label='Дата рождения', widget=forms.DateInput(attrs={'type': 'date'}))
    phone = forms.CharField(label='Телефон', max_length=20)
    email = forms.EmailField(label='Электронная почта')
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Подтверждение пароля', widget=forms.PasswordInput)
    
    def clean_username(self):
        value = self.cleaned_data['username']
        if not re.match(r'^[A-Za-z0-9]+$', value):
            raise forms.ValidationError('Используйте только латинские буквы и цифры')
        if len(value) < 6:
            raise forms.ValidationError('Минимальная длина 6 символов')
        if User.objects.filter(username=value).exists():
            raise forms.ValidationError('Пользователь с таким логином уже существует')
        return value
    
    def clean_password1(self):
        value = self.cleaned_data['password1']
        if len(value) < 8:
            raise forms.ValidationError('Минимальная длина 8 символов')
        return value
    
    def clean(self):
        p1 = self.cleaned_data.get('password1')
        p2 = self.cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Пароли не совпадают')
        return self.cleaned_data

class RequestForm(forms.Form):
    transport = forms.ChoiceField(label='Вид транспорта', choices=[
        ('bus', 'Автобус'),
        ('electric', 'Электробус'),
        ('tram', 'Трамвай'),
    ])
    start_date = forms.DateField(label='Дата начала', widget=forms.DateInput(attrs={'type': 'date'}))
    payment = forms.ChoiceField(label='Способ оплаты', choices=[
        ('cash', 'Наличные'),
        ('card', 'Безналичный'),
    ])
    
    def clean_start_date(self):
        value = self.cleaned_data['start_date']
        if value < date.today():
            raise forms.ValidationError('Дата не может быть в прошлом')
        return value

class ReviewForm(forms.Form):
    rating = forms.ChoiceField(label='Оценка', choices=[
        (1, '1 - Ужасно'),
        (2, '2 - Плохо'),
        (3, '3 - Удовлетворительно'),
        (4, '4 - Хорошо'),
        (5, '5 - Отлично'),
    ])
    text = forms.CharField(label='Текст отзыва', max_length=500, widget=forms.Textarea)