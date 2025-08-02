from django.urls import path
from .views import (
    RecipientListView,
    RecipientCreateView,
    RecipientDetailView,
    RecipientUpdateView,
    RecipientDeleteView,
    ClientListView,
)

urlpatterns = [
    path('recipients/', RecipientListView.as_view(), name='recipient-list'),
    path('recipients/create/', RecipientCreateView.as_view(), name='recipient-create'),
    path('recipients/<int:pk>/', RecipientDetailView.as_view(), name='recipient-detail'),
    path('recipients/<int:pk>/edit/', RecipientUpdateView.as_view(), name='recipient-edit'),
    path('recipients/<int:pk>/delete/', RecipientDeleteView.as_view(), name='recipient-delete'),
    path('clients/', ClientListView.as_view(), name='client-list'),
]

