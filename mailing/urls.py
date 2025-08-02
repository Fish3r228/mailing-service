from django.urls import path
from .views import (
    ClientListView, ClientCreateView,
    MessageListView, MessageCreateView,
    MailingListView, MailingCreateView, MailingDetailView,
    AttemptListView, mailing_send,
    mailing_finish,  # вот сюда добавь
)


app_name = 'mailing'

urlpatterns = [
    # Клиенты
    path('clients/', ClientListView.as_view(), name='client_list'),
    path('clients/create/', ClientCreateView.as_view(), name='client_create'),

    # Сообщения
    path('messages/', MessageListView.as_view(), name='message_list'),
    path('messages/create/', MessageCreateView.as_view(), name='message_create'),

    # Рассылки
    path('', MailingListView.as_view(), name='mailing_list'),
    path('create/', MailingCreateView.as_view(), name='mailing_create'),
    path('<int:pk>/', MailingDetailView.as_view(), name='mailing_detail'),
    path('<int:pk>/send/', mailing_send, name='mailing_send'),

    # Попытки отправки
    path('attempts/', AttemptListView.as_view(), name='attempt_list'),

    # Завершение рассылки
    path('<int:pk>/finish/', mailing_finish, name='mailing_finish'),  # <-- добавь сюда
]

