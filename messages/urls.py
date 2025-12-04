from django.urls import path
from . import views

urlpatterns = [
    path('webhook/', views.webhook_receiver, name='webhook_receiver'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('reply/<int:message_id>/', views.reply_to_message, name='reply_to_message'),
]