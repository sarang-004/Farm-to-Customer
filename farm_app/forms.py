from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Vegetable, SupermarketOrder

class CustomUserCreationForm(UserCreationForm):
    role = forms.ChoiceField(choices=CustomUser.ROLE_CHOICES, required=True)

    class Meta:
        model = CustomUser
        fields = ["username", "email", "password1", "password2", "role"]

class VegetableForm(forms.ModelForm):
    class Meta:
        model = Vegetable
        fields = ["name", "quantity", "freshness_date"]

class SupermarketOrderForm(forms.ModelForm):
    class Meta:
        model = SupermarketOrder
        fields = ["supermarket_name", "vegetable", "quantity_ordered", "delivery_deadline", "farmer", "order_received"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['supermarket_name'].queryset = CustomUser.objects.filter(role="supermarket")
        self.fields['farmer'].queryset = CustomUser.objects.filter(role="farmer")


