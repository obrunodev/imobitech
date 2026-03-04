from django.urls import path
from . import views

app_name = "imoveis"

urlpatterns = [
    path("", views.lista_imoveis, name="list"),
]
