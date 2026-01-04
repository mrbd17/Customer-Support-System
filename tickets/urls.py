from django.urls import path
from . import views

urlpatterns = [
    path('ticket-create/', views.create_ticket,name="ticket_create"),
    path("ticket-detail/<int:ticket_id>/",views.ticket_detail, name="ticket_detail"),
    path("ticket-list/", views.ticket_list, name="ticket-list"),
    path("ticket/<int:ticket_id>/resolve/",views.ticket_resolve,name="ticket_resolve")
]