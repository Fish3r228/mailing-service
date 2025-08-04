from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django import forms
from django.contrib import messages

from .forms import RegisterForm

User = get_user_model()

class RegisterView(CreateView):
    model = User
    form_class = RegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('users:login')


class UserListView(ListView):
    model = User
    template_name = 'users/user_list.html'
    context_object_name = 'users'


@login_required
def block_user(request, pk):
    if not request.user.is_superuser:
        return HttpResponseForbidden('Нет прав')
    user = User.objects.get(pk=pk)
    user.is_active = False
    user.save()
    return redirect('users:user_list')


def blocked_page(request):
    return render(request, 'users/blocked.html')


@login_required
def profile_view(request):
    return render(request, 'users/profile.html')


class EditProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']


@login_required
def edit_profile_view(request):
    user = request.user

    if request.method == 'POST':
        form = EditProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль успешно обновлен.')
            return redirect('users:profile')
    else:
        form = EditProfileForm(instance=user)

    return render(request, 'users/edit_profile.html', {'form': form})
