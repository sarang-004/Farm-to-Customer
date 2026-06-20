from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Vegetable, SupermarketOrder, CustomUser
from .forms import CustomUserCreationForm, VegetableForm, SupermarketOrderForm
from django.contrib.auth.forms import AuthenticationForm

# Home Page
def home(request):
    return render(request, 'farm_app/home.html')

# Registration
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = CustomUserCreationForm()
    return render(request, 'farm_app/register.html', {'form': form})

from django.contrib.auth import get_user_model




# Login
def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Check if Django appended `?next=...` (when login is required for a page)
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)  # Redirect to the page user originally wanted

            # Otherwise, redirect based on role
            return redirect_user_by_role(user)

        else:
            return render(request, "farm_app/login.html", {"error": "Invalid username or password!"})

    return render(request, "farm_app/login.html")



from django.http import HttpResponseForbidden

def redirect_user_by_role(user):
    if user.role == 'farmer':
        return redirect("farmer_dashboard")
    elif user.role == 'supermarket':
        return redirect("supermarket_dashboard")
    elif user.role == 'customer':
        return redirect("customer_dashboard")
    else:
        return HttpResponseForbidden("You do not have permission to access this page.")


# Logout
def user_logout(request):
    logout(request)
    return redirect("home")

# Farmer Dashboard
@login_required
def farmer_dashboard(request):
    return render(request, 'farm_app/farmer_dashboard.html')

# Supermarket Dashboard
@login_required
def supermarket_dashboard(request):
    return render(request, 'farm_app/supermarket_dashboard.html')

# Customer Dashboard
@login_required
def customer_dashboard(request):
    return render(request, 'farm_app/customer_dashboard.html')

# Admin Dashboard
@login_required
def admin_dashboard(request):
    return render(request, 'farm_app/admin_dashboard.html')

# Farmer - Manage Vegetables
@login_required
def vegetable_list(request):
    vegetables = Vegetable.objects.filter(farmer=request.user)
    return render(request, 'farm_app/farmer_veg_list.html', {'vegetables': vegetables})

def add_vegetable(request):
    if request.method == "POST":
        form = VegetableForm(request.POST)
        if form.is_valid():
            vegetable = form.save(commit=False)
            vegetable.farmer = request.user  # Automatically assign the logged-in farmer
            vegetable.save()
            return redirect("farmer_dashboard")
    else:
        form = VegetableForm()
    return render(request, "farm_app/add_vegetable.html", {"form": form})


@login_required
def edit_vegetable(request, veg_id):
    vegetable = get_object_or_404(Vegetable, id=veg_id, farmer=request.user)
    if request.method == 'POST':
        form = VegetableForm(request.POST, instance=vegetable)
        if form.is_valid():
            form.save()
            return redirect('vegetable_list')
    else:
        form = VegetableForm(instance=vegetable)
    return render(request, 'farm_app/edit_vegetable.html', {'form': form})

@login_required
def delete_vegetable(request, veg_id):
    vegetable = get_object_or_404(Vegetable, id=veg_id, farmer=request.user)
    vegetable.delete()
    return redirect('vegetable_list')

# Farmer - View Orders
@login_required
def farmer_orders(request):
    orders = SupermarketOrder.objects.filter(farmer=request.user)
    return render(request, 'farm_app/farmer_orders.html', {'orders': orders})

# Supermarket - Manage Orders
@login_required
def supermarket_orders(request):
    orders = SupermarketOrder.objects.filter(supermarket_name=request.user)
    return render(request, 'farm_app/supermarket_orders.html', {'orders': orders})

@login_required
def add_order(request):
    if request.method == 'POST':
        form = SupermarketOrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.supermarket = request.user
            order.save()
            return redirect('supermarket_orders')
    else:
        form = SupermarketOrderForm()
    return render(request, 'farm_app/add_order.html', {'form': form})

@login_required
def edit_order(request, order_id):
    order = get_object_or_404(SupermarketOrder, id=order_id, supermarket_name=request.user)

    if request.method == 'POST':
        form = SupermarketOrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('supermarket_orders')
    else:
        form = SupermarketOrderForm(instance=order)
    return render(request, 'farm_app/edit_order.html', {'form': form})

@login_required
def delete_order(request, order_id):
    order = get_object_or_404(SupermarketOrder, id=order_id, supermarket_name=request.user)
    order.delete()
    return redirect('supermarket_orders')

# Customer - Search Vegetables
@login_required
def customer_search(request):
    query = request.GET.get('search', '')  # Now it matches the form input name
    if query:
        orders = SupermarketOrder.objects.select_related("vegetable", "supermarket_name").filter(vegetable__name__icontains=query, order_received=True)

    else:
        orders = SupermarketOrder.objects.filter(order_received=True)
    return render(request, 'farm_app/customer_search.html', {'orders': orders, 'query': query})

