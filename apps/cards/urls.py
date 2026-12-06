from django.urls import path
from . import views

app_name = "cards"

urlpatterns = [
    path("", views.card_list, name="list"),
    path("novo/", views.card_create, name="create"),
    path("editar/<int:pk>/", views.card_update, name="update"),
    path("excluir/<int:pk>/", views.card_delete, name="delete"),
]
