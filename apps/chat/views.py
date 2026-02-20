from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import message
from django.db.models import Q
from django.utils.dateformat import DateFormat
from django.http import JsonResponse

# Create your views here.

@login_required
def ChatRoom(request,username):
    r= User.objects.filter(username=username).first()
    messages = message.objects.filter(
        (Q(sender = request.user) & Q(reciver= r)) |
        (Q(sender = r) & Q(reciver= request.user))
    ).order_by("timestem")

    if request.method == 'POST':
        msg = request.POST.get('msg')
        if msg:
            message.objects.create( 
                sender = request.user,
                reciver = r,
                content=msg
            )
    
    return render(request,"chat/chat.html",{"r":r , "messages":messages})

@login_required
def get_messages(request,username):
    r= User.objects.filter(username=username).first()
    messages = message.objects.filter(
        (Q(sender = request.user) & Q(reciver= r)) |
        (Q(sender = r) & Q(reciver= request.user))
    ).order_by("timestem")

    messages_data = [{
        "sender": message.sender.username,
        "content": message.content,
        "timestem": DateFormat(message.timestem).format('H:i')
    }
        for message in messages
    ]
    return JsonResponse({"messages_data"})