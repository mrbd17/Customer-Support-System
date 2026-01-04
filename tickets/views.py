from django.shortcuts import render, redirect, get_object_or_404
from .forms import TicketCreateForm, MessageForm
from django.contrib.auth.decorators import login_required
from .models import Ticket
from django.http import HttpResponseForbidden
from django.utils import timezone


@login_required
def create_ticket(request):
    if request.method == "POST":
        form = TicketCreateForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            return redirect("ticket-list")
    else:
        form = TicketCreateForm()

    return render(request, 'customer/ticket_create.html', {"form": form})


@login_required
def ticket_list(request):
    user = request.user

    if user.profile.role == "customer":
        tickets = Ticket.objects.filter(created_by=user)

    elif user.profile.role == "agent":
        tickets = Ticket.objects.filter(assigned_to=user)

    else:  # admin
        tickets = Ticket.objects.all()

    return render(request, 'customer/ticket_list.html', {"tickets": tickets})


@login_required
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    # 🔐 تحقق الصلاحية
    if request.user != ticket.created_by and request.user.profile.role not in ["admin", "agent"]:
        return HttpResponseForbidden("You are not allowed to view this ticket")

    messages = ticket.messages.all().order_by("created_at")

    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.ticket = ticket
            msg.sender = request.user
            msg.save()

            if ticket.status != "Closed":
                if ticket.messages.count() > 1:
                    ticket.status = "Pending"
                ticket.save()
        return redirect("ticket_detail", ticket_id=ticket.id)
    else:
        form = MessageForm()

    context = {
        "ticket": ticket,
        "messages": messages,
        "form": form
    }
    return render(request, 'customer/ticket_detail.html', context)
def ticket_resolve(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.user != ticket.created_by:
        return HttpResponseForbidden("Not allowed")
    
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "yes":
            ticket.status = "Closed"
            ticket.created_by_customer = True
            ticket.closed_at = timezone.now()
            ticket.save()

        if action == "no":
            ticket.status = "Open"
            ticket.save()
    return redirect("ticket_detail", ticket_id = ticket.id)    