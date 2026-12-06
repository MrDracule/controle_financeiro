
from django.db import models
from apps.cards.models import Card
from apps.categories.models import Category


class Transaction(models.Model):

    TYPE_CHOICES = [
        ("expense", "Despesa"),
        ("income", "Receita"),
    ]

    description = models.CharField(
        max_length=200,
        verbose_name="Descrição"
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Valor"
    )

    transaction_type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES,
        default="expense",
        verbose_name="Tipo"
    )

    card = models.ForeignKey(
        Card,
        on_delete=models.PROTECT,
        related_name="transactions",
        verbose_name="Cartão"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="transactions",
        verbose_name="Categoria"
    )

    date = models.DateField(
        verbose_name="Data da transação"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        verbose_name = "Transação"
        verbose_name_plural = "Transações"
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return self.description
