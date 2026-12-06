
from django import forms
from .models import Card


class CardForm(forms.ModelForm):

    class Meta:
        model = Card

        fields = [
            "name",
            "bank",
            "color",
            "credit_limit",
            "is_active",
        ]

        labels = {
            "name": "Nome do cartão",
            "bank": "Banco",
            "color": "Cor do cartão",
            "credit_limit": "Limite de crédito",
            "is_active": "Cartão ativo",
        }

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ex: Cartão Nubank",
            }),

            "bank": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ex: Nubank",
            }),

            "color": forms.TextInput(attrs={
                "class": "form-control form-control-color",
                "type": "color",
            }),

            "credit_limit": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Ex: 1500.00",
                "step": "0.01",
                "min": "0",
            }),

            "is_active": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
        }
