from django.shortcuts import redirect

class BlockedUserMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated and getattr(request.user, 'is_blocked', False):
            # Редирект на страницу "Заблокирован"
            return redirect('blocked-page')
        return self.get_response(request)
