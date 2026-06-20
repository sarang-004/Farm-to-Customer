from django.urls import path
from . import views

urlpatterns = [
    # Home, Login & Registration
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),

    # Dashboards
    path("farmer/dashboard/", views.farmer_dashboard, name="farmer_dashboard"),
    path("supermarket/dashboard/", views.supermarket_dashboard, name="supermarket_dashboard"),
    path("customer/dashboard/", views.customer_dashboard, name="customer_dashboard"),
    #path("admin/dashboard/", views.admin_dashboard, name="admin_dashboard"),

    # Farmer - Manage Vegetables
    path("farmer/vegetables/", views.vegetable_list, name="vegetable_list"),
    path("farmer/vegetables/add/", views.add_vegetable, name="add_vegetable"),
    path("farmer/vegetables/edit/<int:veg_id>/", views.edit_vegetable, name="edit_vegetable"),
    path("farmer/vegetables/delete/<int:veg_id>/", views.delete_vegetable, name="delete_vegetable"),

    # Farmer - View Orders
    path("farmer/orders/", views.farmer_orders, name="farmer_orders"),

    # Supermarket - Manage Orders
    path("supermarket/orders/", views.supermarket_orders, name="supermarket_orders"),
    path("supermarket/orders/add/", views.add_order, name="add_order"),
    path("supermarket/orders/edit/<int:order_id>/", views.edit_order, name="edit_order"),
    path("supermarket/orders/delete/<int:order_id>/", views.delete_order, name="delete_order"),

    # Customer - Search Vegetables
    path("customer/search/", views.customer_search, name="customer_search"),
]
