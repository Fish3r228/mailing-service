# my_messages/urls.py
from django.urls import path
from .views import MessageListView, MessageCreateView, MessageDetailView, MessageUpdateView, MessageDeleteView

urlpatterns = [
    path('', MessageListView.as_view(), name='message-list'),
    path('create/', MessageCreateView.as_view(), name='message-create'),
    path('<int:pk>/', MessageDetailView.as_view(), name='message-detail'),
    path('<int:pk>/edit/', MessageUpdateView.as_view(), name='message-edit'),
    path('<int:pk>/delete/', MessageDeleteView.as_view(), name='message-delete'),
]
