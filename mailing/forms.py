from django import forms
from clients.models import Customer
from my_messages.models import Message
from .models import Mailing
from users.models import User


class MailingForm(forms.ModelForm):
    owner = forms.ModelChoiceField(
        queryset=User.objects.all(),
        label='Владелец',
        required=True
    )

    class Meta:
        model = Mailing
        fields = ['owner', 'name', 'message', 'recipients']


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
