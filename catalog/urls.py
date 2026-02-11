from django.urls import path
from . import views

urlpatterns = [
    path('catalog/', views.catalog),
    path('catalog/<slug:slug>/', views.phone_detail),
]
