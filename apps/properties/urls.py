from django.urls import path
from . import views

app_name = "properties"

urlpatterns = [
    path("", views.PropertyListView.as_view(), name="list"),
    path("create/", views.PropertyCreateView.as_view(), name="create"),
    path("modal/<int:pk>/", views.property_detail_modal, name="detail_modal"),
    path("<slug:slug>/", views.PropertyDetailView.as_view(), name="detail"),
    path("<slug:slug>/update/", views.PropertyUpdateView.as_view(), name="update"),
    path("<slug:slug>/delete/", views.PropertyDeleteView.as_view(), name="delete"),
]
