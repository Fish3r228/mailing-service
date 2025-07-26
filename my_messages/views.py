from django.shortcuts import render, redirect
from .forms import MessageForm
from .models import Message


def index(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = MessageForm()

    messages = Message.objects.order_by('-created_at')
    return render(request, 'my_messages/index.html', {'form': form, 'messages': messages})
#