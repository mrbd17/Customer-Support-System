from django.shortcuts import render,redirect,get_object_or_404
from tickets.models import Ticket , TicketMessage
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.http import HttpResponseForbidden
from django.contrib.auth.models import User
# Create your views here

@login_required
def customer_dashboard(request):
    if request.user.profile.role !="customer":
        return HttpResponseForbidden()

    my_tickets = Ticket.objects.filter(created_by=request.user).order_by("-created_at")

    closed_tickets = my_tickets.filter(status="Closed").count()

    open_tickets = my_tickets.filter(status="Open").count()

    pending_tickets = my_tickets.filter(status="Pending").count()

    context= {
        "my_tickets": my_tickets,
        "closed_tickets":closed_tickets,
        "open_tickets":open_tickets,
        "pending_tickets": pending_tickets,
    }
 
    return render(request, 'customer/customer_dashboard.html', context)
@login_required
def agent_dashboard(request):

    user = request.user
    if user.profile.role != "agent":
        return HttpResponseForbidden()
    
    
    assigned_tickets = Ticket.objects.filter(assigned_to = user)

    assigned_count = assigned_tickets.count()


    closed_today= assigned_tickets.filter(
        status="Closed",
        created_at__date= timezone.now().date()
    ).count()

    unanswered = []

    for ticket in assigned_tickets:
        last_message = ticket.messages.last()
        if last_message and  last_message.sender.profile.role == "customer" and ticket.status != "Closed":
            unanswered.append(ticket)

    context = {
        "tickets":assigned_tickets,
        "assigned_count": assigned_count,
        "closed_today_count":closed_today,
        "unanswered_count": len(unanswered),
    }
    
    return render(request, 'Agent/agent_dashboard.html',context)
@login_required
def admin_dashboard(request):
    if  request.user.profile.role !="admin":
        return redirect("customer_dashboard")
    
    total_users = User.objects.count()

    agents = User.objects.filter(profile__role="agent")

    open_tickets = Ticket.objects.filter(status="Open").count()
    pending_tickets = Ticket.objects.filter(status="Pending").count()
    closed_tickets = Ticket.objects.filter(status="Closed").count()

    recent_tickets = Ticket.objects.all().order_by("-created_at")[:5]

    context = {
        "agents":agents,
        "total_users":total_users,
        "open_tickets":open_tickets,
        "pending_tickets":pending_tickets,
        "closed_tickets":closed_tickets,
        "recent_tickets":recent_tickets
    }

    return render(request, "Admin/admin_dashboard.html",context)
@login_required
def assing_ticket(request, ticket_id):
    if request.user.profile.role != "admin":
        return redirect("customer_dashboard")

    
    
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == "POST":
        agent_id = request.POST.get("agent")
        ticket.assigned_to_id = agent_id
        ticket.status = "Pending"
        ticket.save()

    return redirect("admin_dashboard")