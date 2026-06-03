from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('chatbot-api/', views.chatbot_api, name='chatbot_api'),
]
