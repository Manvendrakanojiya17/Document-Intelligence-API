from django.urls import path
from . import views

urlpatterns = [
    path('donutAi/', views.parse_image),
]
