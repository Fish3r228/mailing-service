from django.urls import path
from .views import (
    RecipientListView,
    RecipientCreateView,
    RecipientDetailView,
    RecipientUpdateView,
    RecipientDeleteView,
    ClientListView, ClientDetailView,
    ClientCreateView, ClientUpdateView, ClientDeleteView,
)

app_name = 'clients'

urlpatterns = [
    # Маршруты для Recipient (получателей рассылок)
    path('recipients/', RecipientListView.as_view(), name='recipient-list'),
    path('recipients/create/', RecipientCreateView.as_view(), name='recipient-create'),
    path('recipients/<int:pk>/', RecipientDetailView.as_view(), name='recipient-detail'),
    path('recipients/<int:pk>/edit/', RecipientUpdateView.as_view(), name='recipient-edit'),
    path('recipients/<int:pk>/delete/', RecipientDeleteView.as_view(), name='recipient-delete'),

    # Маршруты для Client (клиентов)
    path('clients/', ClientListView.as_view(), name='client_list'),
    path('clients/create/', ClientCreateView.as_view(), name='client_create'),
    path('clients/<int:pk>/', ClientDetailView.as_view(), name='client_detail'),
    path('clients/<int:pk>/update/', ClientUpdateView.as_view(), name='client_update'),
    path('clients/<int:pk>/delete/', ClientDeleteView.as_view(), name='client_delete'),
]
