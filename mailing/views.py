from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Mailing, Message, SendingAttempt
from clients.models import Customer
from .forms import ClientForm, MessageForm, MailingForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import user_passes_test

# Клиенты
class ClientListView(LoginRequiredMixin, ListView):
    model = Customer
    template_name = 'mailing/client_list.html'

    def get_queryset(self):
        return Customer.objects.filter(owner=self.request.user)

class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Customer
    form_class = ClientForm
    template_name = 'mailing/client_form.html'
    success_url = reverse_lazy('mailing:client_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

# Сообщения
class MessageListView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'mailing/message_list.html'

    def get_queryset(self):
        return Message.objects.filter(owner=self.request.user)

class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing/message_form.html'
    success_url = reverse_lazy('mailing:message_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

# Рассылки
class MailingListView(LoginRequiredMixin, ListView):
    model = Mailing
    template_name = 'mailing/mailing_list.html'

    def get_queryset(self):
        return Mailing.objects.filter(owner=self.request.user)

class MailingCreateView(LoginRequiredMixin, CreateView):
    model = Mailing
    form_class = MailingForm
    template_name = 'mailing/mailing_form.html'
    success_url = reverse_lazy('mailing:mailing_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class MailingDetailView(LoginRequiredMixin, DetailView):
    model = Mailing
    template_name = 'mailing/mailing_detail.html'

# Представление списка попыток отправки (AttemptListView)
class AttemptListView(LoginRequiredMixin, ListView):
    model = SendingAttempt
    template_name = 'mailing/attempt_list.html'

    def get_queryset(self):
        user = self.request.user
        if user.is_manager:
            return SendingAttempt.objects.all()
        else:
            # Пользователь видит только свои попытки — связанные с рассылками, которые он создал
            return SendingAttempt.objects.filter(mailing__owner=user)

@login_required
@require_POST
def mailing_send(request, pk):
    mailing = get_object_or_404(Mailing, pk=pk, owner=request.user)

    if mailing.status != 'created':
        return redirect('mailing:mailing_detail', pk=pk)

    recipients = mailing.recipients.all()
    for recipient in recipients:
        SendingAttempt.objects.create(
            mailing=mailing,
            recipient=recipient,
            status='pending',
            server_response=''
        )

    mailing.status = 'running'
    mailing.save()

    return redirect('mailing:mailing_detail', pk=pk)

@login_required
@user_passes_test(lambda u: getattr(u, 'is_manager', False))
@require_POST
def mailing_finish(request, pk):
    mailing = get_object_or_404(Mailing, pk=pk)
    mailing.status = 'finished'
    mailing.save()
    return redirect('mailing:mailing_detail', pk=pk)
