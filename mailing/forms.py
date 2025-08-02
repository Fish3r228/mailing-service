# mailing/forms.py

from django import forms
from clients.models import Customer
from my_messages.models import Message
from .models import Mailing


class MailingForm(forms.ModelForm):
    class Meta:
        model = Mailing
        fields = ['name', 'message', 'recipients', 'status']
        widgets = {
            'recipients': forms.CheckboxSelectMultiple(),
            'status': forms.Select(),
        }


class ClientForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['email', 'name']
        widgets = {
            'email': forms.EmailInput(attrs={'placeholder': 'example@mail.com'}),
            'name': forms.TextInput(attrs={'placeholder': 'ФИО'}),
        }


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        exclude = ['sender']  # поле будет устанавливаться в представлении
        widgets = {
            'subject': forms.TextInput(attrs={'placeholder': 'Тема письма'}),
            'body': forms.Textarea(attrs={'placeholder': 'Текст письма'}),
        }
