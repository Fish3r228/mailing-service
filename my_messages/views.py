from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Message

class MessageListView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'mailing/message_list.html'

    def get_queryset(self):
        return Message.objects.filter(author=self.request.user)

class MessageDetailView(LoginRequiredMixin, DetailView):
    model = Message
    template_name = 'my_messages/message_list.html'

    def get_queryset(self):
        # Ограничиваем доступ к сообщениям текущего пользователя
        return Message.objects.filter(author=self.request.user)

class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    fields = ['title', 'body']
    template_name = 'my_messages/message_form.html'
    success_url = reverse_lazy('message-list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class MessageUpdateView(LoginRequiredMixin, UpdateView):
    model = Message
    fields = ['title', 'body']
    template_name = 'my_messages/message_form.html'
    success_url = reverse_lazy('message-list')

    def get_queryset(self):
        # Разрешаем редактировать только свои сообщения
        return Message.objects.filter(author=self.request.user)

class MessageDeleteView(LoginRequiredMixin, DeleteView):
    model = Message
    template_name = 'my_messages/message_confirm_delete.html'
    success_url = reverse_lazy('message-list')

    def get_queryset(self):
        # Разрешаем удалять только свои сообщения
        return Message.objects.filter(author=self.request.user)
