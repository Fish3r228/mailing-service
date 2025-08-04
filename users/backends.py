from django.contrib.auth.backends import ModelBackend

class BlockedUserBackend(ModelBackend):
    def user_can_authenticate(self, user):
        # проверяем, что пользователь активен (стандартная проверка)
        is_active = super().user_can_authenticate(user)
        # возвращаем True только если пользователь активен и НЕ заблокирован
        return is_active and not user.is_blocked
