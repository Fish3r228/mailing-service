from django.urls import path
from .views import (
    ClientListView, ClientCreateView,
    MessageListView, MessageCreateView,
    MailingListView, MailingCreateView,
)

app_name = 'mailing'

urlpatterns = [
    path('clients/', ClientListView.as_view(), name='client_list'),
    path('clients/create/', ClientCreateView.as_view(), name='client_create'),

    path('my_messages/', MessageListView.as_view(), name='message_list'),
    path('my_messages/create/', MessageCreateView.as_view(), name='message_create'),

    path('mailings/', MailingListView.as_view(), name='mailing_list'),
    path('mailings/create/', MailingCreateView.as_view(), name='mailing_create'),
]
#