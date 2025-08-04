from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from .models import Recipient, Customer, Client
from django.contrib.auth.mixins import LoginRequiredMixin


# CRUD для Recipient
class RecipientListView(ListView):
    model = Recipient
    template_name = 'recipients/recipient_list.html'
    context_object_name = 'recipients'

class RecipientCreateView(CreateView):
    model = Recipient
    fields = ['name', 'email']  # добавьте сюда другие поля, если нужны
    template_name = 'recipients/recipient_form.html'
    success_url = reverse_lazy('recipient-list')

class RecipientDetailView(DetailView):
    model = Recipient
    template_name = 'recipients/recipient_detail.html'
    context_object_name = 'recipient'

class RecipientUpdateView(UpdateView):
    model = Recipient
    fields = ['name', 'email']  # остальные поля тоже сюда можно добавить
    template_name = 'recipients/recipient_form.html'
    success_url = reverse_lazy('recipient-list')

class RecipientDeleteView(DeleteView):
    model = Recipient
    template_name = 'recipients/recipient_confirm_delete.html'
    success_url = reverse_lazy('recipient-list')

# Список клиентов
class ClientListView(ListView):
    model = Customer
    template_name = 'clients/client_list.html'
    context_object_name = 'clients'


class ClientListView(LoginRequiredMixin, ListView):
    model = Customer
    template_name = 'clients/client_list.html'  # путь к шаблону
    context_object_name = 'clients'

    def get_queryset(self):
        # показываем только клиентов текущего пользователя (владельца)
        return Customer.objects.filter(owner=self.request.user)


class ClientDetailView(LoginRequiredMixin, DetailView):
    model = Client
    template_name = 'clients/client_detail.html'
    context_object_name = 'client'


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    fields = ['name', 'email']
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('clients:client_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    fields = ['name', 'email']
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('clients:client_list')


class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = 'clients/client_confirm_delete.html'
    success_url = reverse_lazy('clients:client_list')