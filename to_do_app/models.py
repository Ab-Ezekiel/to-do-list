from django.db import models
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('L', 'Low'),
        ('M', 'Medium'),
        ('H', 'High'),
        
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    priority = models.CharField(max_length=1, choices=PRIORITY_CHOICES, default='M')
    
    def __str__(self):
        return self.title
    
    def is_overdue(self):
        return self.due_date and self.due_date < timezone.now() and not self.completed
    
    def is_due_soon(self):
        return self.due_date and timezone.now() <= self.due_date <= timezone.now() + timedelta(hours=1)
    
    def is_due_today(self):
        if self.due_date:
            now = timezone.now()
            return (self.due_date.date() == now.date())
        return False
    

# Create your models here.
