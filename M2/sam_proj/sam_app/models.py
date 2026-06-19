from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=200)
    birth_date = models.DateField()
    phone = models.CharField(max_length=20)
    
    def __str__(self):
        return self.full_name

class Request(models.Model):
    TRANSPORT_CHOICES = [
        ('bus', 'Автобус'),
        ('electric', 'Электробус'),
        ('tram', 'Трамвай'),
    ]
    
    PAYMENT_CHOICES = [
        ('cash', 'Наличные'),
        ('card', 'Безналичный'),
    ]
    
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'Идёт обучение'),
        ('finished', 'Обучение завершено'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requests')
    transport = models.CharField(max_length=10, choices=TRANSPORT_CHOICES)
    start_date = models.DateField()
    payment = models.CharField(max_length=10, choices=PAYMENT_CHOICES)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.get_transport_display()}"

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    request = models.OneToOneField(Request, on_delete=models.CASCADE, related_name='review')
    text = models.TextField(max_length=500)
    rating = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Отзыв от {self.user.username}"