from django.db import models
from django.contrib.auth import get_user_model
from clients.models import Customer
from my_messages.models import Message

User = get_user_model()

class Mailing(models.Model):
    STATUS_CHOICES = [
        ('created', 'Создана'),
        ('running', 'В процессе'),
        ('completed', 'Завершена'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    message = models.ForeignKey(Message, on_delete=models.CASCADE)
    recipients = models.ManyToManyField(Customer)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='created')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class SendingAttempt(models.Model):
    mailing = models.ForeignKey(Mailing, on_delete=models.CASCADE)
    recipient = models.ForeignKey(Customer, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20)  # success / fail
    server_response = models.TextField(blank=True)

    def __str__(self):
        return f"{self.mailing.name} -> {self.recipient.email} at {self.timestamp}"
