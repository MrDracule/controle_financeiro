from django.contrib import admin
from .models import Card


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "bank",
        "credit_limit",
        "is_active",
    )

    list_filter = ("is_active", "bank")

    search_fields = ("name", "bank")