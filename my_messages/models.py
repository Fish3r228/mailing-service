from django.conf import settings
from django.db import models

class Message(models.Model):
    subject = models.CharField(max_length=255)
    body = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='messages'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject


class Mailing(models.Model):
    STATUS_CHOICES = [
        ('created', 'Created'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        related_name='mailings_my_messages'
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='mailings_my_messages_owner'
    )
    recipients = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='mailings_as_recipient',
        blank=True,
        verbose_name='Получатели рассылки'
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='created')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Mailing {self.id} ({self.status})"


class SendingAttempt(models.Model):
    mailing = models.ForeignKey(
        Mailing,
        on_delete=models.CASCADE,
        related_name='sending_attempts'
    )
    recipient = models.EmailField()
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20)

    def __str__(self):
        return f"Attempt to {self.recipient} at {self.timestamp}"
