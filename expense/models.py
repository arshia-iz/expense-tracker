from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Category (models.Model):
    TYPES = [
    ("income", "income"),
    ("expense", "expense"),
]
    name = models.CharField(max_length=255)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    type = models.CharField(max_length=100,choices= TYPES)
    
    def __str__(self):
        return self.name

class Transaction (models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    amount = models.IntegerField()
    date = models.DateTimeField(auto_now=False, auto_now_add=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return str(self.amount)