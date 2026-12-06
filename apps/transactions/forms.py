
from django import forms
from .models import Transaction


class TransactionForm(forms.ModelForm):

    class Meta:
        model = Transaction

        fields = [
            "description",
            "amount",
            "transaction_type",
            "card",
            "category",
            "date",
        ]

        labels = {
            "description": "Descrição",
            "amount": "Valor",
            "transaction_type": "Tipo de transação",
            "card": "Cartão",
            "category": "Categoria",
            "date": "Data da transação",
        }

        widgets = {
            "description": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ex: Compra no supermercado",
            }),

            "amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "0,00",
                "step": "0.01",
            }),

            "transaction_type": forms.Select(attrs={
                "class": "form-select",
            }),

            "card": forms.Select(attrs={
                "class": "form-select",
            }),

            "category": forms.Select(attrs={
                "class": "form-select",
            }),

            "date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
            }),
        }
