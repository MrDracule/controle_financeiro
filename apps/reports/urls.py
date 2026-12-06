
from django.urls import path

from . import views

app_name = "reports"

urlpatterns = [
    path("", views.report_list, name="list"),
    path("exportar/csv/", views.report_export_csv, name="export_csv"),
    path("exportar/pdf/", views.report_export_pdf, name="export_pdf"),
]
