from django.conf import settings
from django.db import models


class Recipient(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    # Другие поля

    def __str__(self):
        return self.name


class Customer(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='customers'
    )
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Client(models.Model):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='clients'
    )

    def __str__(self):
        return f"{self.name} <{self.email}>"