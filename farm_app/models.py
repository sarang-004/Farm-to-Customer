from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
# Custom User Model

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('farmer', 'Farmer'),
        ('supermarket', 'Supermarket'),
        ('customer', 'Customer'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')

    groups = models.ManyToManyField(Group, related_name="customuser_groups", blank=True)
    user_permissions = models.ManyToManyField(Permission, related_name="customuser_permissions", blank=True)

    def __str__(self):
        return self.username


# Vegetable Model
class Vegetable(models.Model):
    farmer = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    freshness_date = models.DateField()

    def __str__(self):
        return f"{self.name} ({self.quantity})"

# Supermarket Order Model
class SupermarketOrder(models.Model):
    supermarket_name = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={"role": "supermarket"})
    vegetable = models.ForeignKey(Vegetable, on_delete=models.CASCADE)
    quantity_ordered = models.PositiveIntegerField()
    delivery_deadline = models.DateField()
    farmer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="orders", limit_choices_to={"role": "farmer"}, null=True, blank=True)
    order_received = models.BooleanField(default=False)

    def __str__(self):
        return f"Order {self.id} - {self.supermarket_name}"

