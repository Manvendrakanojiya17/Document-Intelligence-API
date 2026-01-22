from django.urls import path
from . import views

urlpatterns = [
    path('paddleOCR/', views.parse_image),
]
