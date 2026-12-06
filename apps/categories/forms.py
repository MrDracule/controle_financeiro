
from django import forms
from .models import Category


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "color", "icon"]

        labels = {
            "name": "Nome da categoria",
            "color": "Cor da categoria",
            "icon": "Ícone",
        }

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ex: Alimentação",
            }),
            "color": forms.TextInput(attrs={
                "class": "form-control form-control-color",
                "type": "color",
            }),
            "icon": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ex: 🍔",
            }),
        }