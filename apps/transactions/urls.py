from django.urls import path
from . import views

app_name = "transactions"

urlpatterns = [
    path("", views.transaction_list, name="list"),
    path("nova/", views.transaction_create, name="create"),
    path("editar/<int:pk>/", views.transaction_update, name="update"),
    path("excluir/<int:pk>/", views.transaction_delete, name="delete"),
]
