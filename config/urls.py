
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.dashboard.urls")),
    path("cartoes/", include("apps.cards.urls")),
    path("categorias/", include("apps.categories.urls")),
    path("transacoes/", include("apps.transactions.urls")),
    path("relatorios/", include("apps.reports.urls")),
]