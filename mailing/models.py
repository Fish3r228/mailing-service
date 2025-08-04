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

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='mailings',  # добавил related_name для обратной связи
        verbose_name='Владелец'
    )
    name = models.CharField(max_length=100, verbose_name='Название рассылки')
    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        related_name='mailings',
        verbose_name='Сообщение'
    )
    recipients = models.ManyToManyField(
        Customer,
        related_name='mailings',
        verbose_name='Получатели'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='created',
        verbose_name='Статус'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f"{self.name} (от {self.owner.username})"

    class Meta:
        verbose_name = 'Рассылка'
        verbose_name_plural = 'Рассылки'


class SendingAttempt(models.Model):
    mailing = models.ForeignKey(
        Mailing,
        on_delete=models.CASCADE,
        related_name='sending_attempts',
        verbose_name='Рассылка'
    )
    recipient = models.EmailField(verbose_name='Email получателя')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Дата и время отправки')
    status = models.CharField(max_length=20, verbose_name='Статус отправки')
    server_response = models.TextField(blank=True, verbose_name='Ответ сервера')

    def __str__(self):
        return f"Попытка {self.recipient} в {self.timestamp}"

    class Meta:
        verbose_name = 'Попытка отправки'
        verbose_name_plural = 'Попытки отправки'
