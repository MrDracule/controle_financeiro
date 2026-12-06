
from django.db import models


class Card(models.Model):

    name = models.CharField(
        max_length=100,
        verbose_name="Nome do cartão"
    )

    bank = models.CharField(
        max_length=100,
        verbose_name="Banco",
        blank=True
    )

    color = models.CharField(
        max_length=7,
        default="#6366f1",
        verbose_name="Cor do cartão"
    )

    credit_limit = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name="Limite de crédito"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Cartão ativo"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        verbose_name = "Cartão"
        verbose_name_plural = "Cartões"
        ordering = ["name"]

    def __str__(self):
        return self.name