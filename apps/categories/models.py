
from django.db import models


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nome da categoria"
    )

    color = models.CharField(
        max_length=7,
        default="#6366f1",
        verbose_name="Cor da categoria"
    )

    icon = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="Ícone"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["name"]

    def __str__(self):
        return self.name