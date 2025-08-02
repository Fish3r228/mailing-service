from django.contrib import admin
from .models import Customer

@admin.register(Customer)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'get_owner']

    def get_owner(self, obj):
        # В Customer нет поля user или owner, можно вернуть пустое или удалить метод
        return '-'  # или None, если owner нет
    get_owner.short_description = 'Owner'
