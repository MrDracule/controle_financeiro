from django.urls import path
from . import views

app_name = "categories"

urlpatterns = [
    path("", views.category_list, name="list"),
    path("novo/", views.category_create, name="create"),
    path("editar/<int:pk>/", views.category_update, name="update"),
    path("excluir/<int:pk>/", views.category_delete, name="delete"),
]
