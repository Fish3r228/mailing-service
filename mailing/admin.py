from django.contrib import admin
from .models import Mailing, SendingAttempt
from my_messages.models import Message

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('subject',)  # убрал 'owner' — такого поля нет в Message
    search_fields = ('subject',)

@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    list_display = ('id', 'status', 'created_at', 'owner')  # заменил start_time/end_time на created_at
    list_filter = ('status',)

@admin.register(SendingAttempt)
class SendingAttemptAdmin(admin.ModelAdmin):
    list_display = ('mailing', 'recipient', 'timestamp', 'status')
    list_filter = ('status', 'timestamp')
    search_fields = ('recipient__email',)
