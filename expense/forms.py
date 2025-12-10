from django import forms
from .models import Category,Transaction
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


#category form

class CategoryForm(forms.ModelForm):
    
    class Meta :
        model = Category
        fields = ["name","type"]




#transaction form

class TransactionForm(forms.ModelForm):

    class Meta:
        model = Transaction
        fields = ['category', 'amount', 'description']





#login form

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "password1", "password2"]
