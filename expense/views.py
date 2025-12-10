from django.shortcuts import render,redirect
from .models import Category,Transaction
from .forms import CategoryForm,TransactionForm
from .forms import SignUpForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import get_object_or_404
# Create your views here.

#home
def home (request):
    return render (request,"expense/home.html")
#category functions

@login_required(login_url='login')
def category_list(request):
    category = Category.objects.filter(user=request.user)
    context = {"category": category}
    return render(request, "expense/category_list.html", context)

@login_required(login_url='login')
def add_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user 
            category.save()
            return redirect("category_list")
    else:
        form = CategoryForm()

    context = {"form": form}
    return render(request, "expense/add_category.html", context)
    
@login_required(login_url='login')
def edit_category(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)  
    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect("category_list")
    else:
        form = CategoryForm(instance=category)
    context = {"form": form}
    return render(request, "expense/add_category.html", context)


@login_required(login_url='login')
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)
    if request.method == "POST":
        category.delete()
        return redirect("category_list")
    return render(request, "expense/delete_confirm.html", {"object": category, "type": "دسته‌بندی"})



# transactions functions
@login_required(login_url='login')
def transaction_list(request):
    transaction = Transaction.objects.filter(user=request.user)
    context = {"transactions": transaction}
    return render(request, "expense/transaction_list.html", context)




@login_required(login_url='login')  
def add_transaction(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect("transaction_list")
    else:
        form = TransactionForm()
    
    context = {"form": form}
    return render(request, "expense/add_transaction.html", context)

@login_required(login_url='login')
def edit_transaction(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk, user=request.user)
    if request.method == "POST":
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            return redirect("transaction_list")
    else:
        form = TransactionForm(instance=transaction)
    context = {"form": form}
    return render(request, "expense/add_transaction.html", context)


@login_required(login_url='login')
def delete_transaction(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk, user=request.user)
    if request.method == "POST":
        transaction.delete()
        return redirect("transaction_list")
    return render(request, "expense/delete_confirm.html", {"object": transaction, "type": "تراکنش"})


#login views





def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  
            return redirect("home")  
    else:
        form = SignUpForm()
    
    context = {
        "form": form
    }
    return render(request, "expense/signup.html", context)

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("home")
    else:
        form = AuthenticationForm()
    
    context = {"form": form}
    return render(request, "expense/login.html", context)

#logout
def logout_view(request):
    logout(request)
    return redirect("home")